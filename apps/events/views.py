from datetime import datetime, date
import csv
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db import models
from django.http import HttpResponse
from django.utils import timezone

from apps.common.decorators import student_required, alumni_required, admin_required
from .models import Event, EventRegistration
from .forms import EventForm, EventRegistrationForm

@admin_required
def admin_events_list(request):
    """Displays existing events and handles posting new events using EventForm."""
    events = Event.objects.all().order_by('-date', '-time')
    form = EventForm()
    
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.created_by = request.user
            event.save()
            messages.success(request, f"Successfully created event: '{event.title}'!")
            return redirect('admin_events_list')
            
    context = {
        'events': events,
        'form': form,
    }
    return render(request, 'admin/events_manage.html', context)


@admin_required
def admin_event_delete(request, event_id):
    """Handles event deletion."""
    if request.method == 'POST':
        try:
            event = Event.objects.get(id=event_id)
            title = event.title
            event.delete()
            messages.success(request, f"Successfully deleted event: '{title}'.")
        except Event.DoesNotExist:
            messages.error(request, "Event not found.")
    return redirect('admin_events_list')


@login_required
def event_upcoming_list(request):
    is_admin = request.user.is_superuser or request.user.is_staff
    is_student = hasattr(request.user, 'student_profile')
    is_alumni = hasattr(request.user, 'alumni_profile')

    if not (is_admin or is_student or is_alumni):
        messages.error(request, "Access denied.")
        return redirect('landing')

    today = timezone.localdate()
    events_qs = Event.objects.filter(date__gte=today).order_by('date', 'time')

    # Get user registrations map to show status / register options
    user_registrations = {}
    regs = EventRegistration.objects.filter(user=request.user)
    for r in regs:
        user_registrations[r.event_id] = r.attendance_status

    # Decorate events with registration status for simple template rendering
    events_list = []
    for event in events_qs:
        event_dt = timezone.make_aware(datetime.combine(event.date, event.time), timezone.get_current_timezone())
        has_started = timezone.now() > event_dt
        status = user_registrations.get(event.id, None)
        events_list.append({
            'event': event,
            'reg_status': status,
            'has_started': has_started,
            'is_registered': status == 'REGISTERED',
            'is_cancelled': status == 'CANCELLED',
        })

    paginator = Paginator(events_list, 6)
    page_number = request.GET.get('page')
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    context = {
        'page_obj': page_obj,
    }
    return render(request, 'events/upcoming_events.html', context)


@login_required
def event_details_view(request, event_id):
    try:
        event = Event.objects.get(id=event_id)
    except Event.DoesNotExist:
        messages.error(request, "Event not found.")
        return redirect('event_upcoming_list')

    event_dt = timezone.make_aware(datetime.combine(event.date, event.time), timezone.get_current_timezone())
    has_started = timezone.now() > event_dt

    reg = EventRegistration.objects.filter(event=event, user=request.user).first()
    reg_status = reg.attendance_status if reg else None

    active_count = EventRegistration.objects.filter(event=event, attendance_status='REGISTERED').count()
    attended_count = EventRegistration.objects.filter(event=event, attendance_status='ATTENDED').count()
    total_participants = active_count + attended_count

    context = {
        'event': event,
        'has_started': has_started,
        'reg': reg,
        'reg_status': reg_status,
        'total_participants': total_participants,
    }
    return render(request, 'events/event_detail.html', context)


@login_required
def event_register_view(request, event_id):
    if request.method != 'POST':
        return redirect('event_details_view', event_id=event_id)

    try:
        event = Event.objects.get(id=event_id)
    except Event.DoesNotExist:
        messages.error(request, "Event not found.")
        return redirect('event_upcoming_list')

    event_dt = timezone.make_aware(datetime.combine(event.date, event.time), timezone.get_current_timezone())
    if timezone.now() > event_dt:
        messages.error(request, "Registration is closed because this event has already started.")
        return redirect('event_details_view', event_id=event_id)

    reg, created = EventRegistration.objects.get_or_create(
        event=event,
        user=request.user,
        defaults={'attendance_status': 'REGISTERED'}
    )

    if not created:
        if reg.attendance_status == 'CANCELLED':
            reg.attendance_status = 'REGISTERED'
            reg.registration_date = timezone.now()
            reg.save()
            messages.success(request, f"You have successfully re-registered for {event.title}!")
        elif reg.attendance_status in ['REGISTERED', 'ATTENDED']:
            messages.warning(request, "You are already registered for this event.")
        else:
            messages.error(request, f"Cannot register. Current status is {reg.attendance_status}.")
    else:
        messages.success(request, f"You have successfully registered for {event.title}!")

    return redirect('event_details_view', event_id=event_id)


@login_required
def event_cancel_registration_view(request, registration_id):
    if request.method != 'POST':
        return redirect('event_upcoming_list')

    try:
        reg = EventRegistration.objects.select_related('event').get(id=registration_id, user=request.user)
    except EventRegistration.DoesNotExist:
        messages.error(request, "Registration not found.")
        return redirect('event_upcoming_list')

    event = reg.event
    event_dt = timezone.make_aware(datetime.combine(event.date, event.time), timezone.get_current_timezone())
    if timezone.now() > event_dt:
        messages.error(request, "You cannot cancel registration after the event has started.")
        return redirect('event_details_view', event_id=event.id)

    reg.attendance_status = 'CANCELLED'
    reg.save()
    messages.warning(request, f"Your registration for {event.title} has been cancelled.")
    return redirect('event_details_view', event_id=event.id)


@login_required
def event_my_registrations(request):
    is_student = hasattr(request.user, 'student_profile')
    is_alumni = hasattr(request.user, 'alumni_profile')

    if not (is_student or is_alumni):
        messages.error(request, "Access denied. Only students and alumni can view registrations.")
        return redirect('landing')

    tab = request.GET.get('tab', 'active').strip().lower()

    today = timezone.localdate()
    regs_qs = EventRegistration.objects.filter(user=request.user).select_related('event').order_by('-registration_date')

    if tab == 'history':
        regs = [
            r for r in regs_qs
            if r.attendance_status in ['ATTENDED', 'ABSENT', 'CANCELLED'] or r.event.date < today
        ]
    else:
        regs = [
            r for r in regs_qs
            if r.attendance_status == 'REGISTERED' and r.event.date >= today
        ]

    paginator = Paginator(regs, 6)
    page_number = request.GET.get('page')
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    query_params = request.GET.copy()
    if 'page' in query_params:
        query_params.pop('page')
    query_string = query_params.urlencode()

    context = {
        'page_obj': page_obj,
        'tab': tab,
        'query_string': query_string,
    }
    return render(request, 'events/my_registrations.html', context)


@admin_required
def admin_event_participants(request):
    registrations = EventRegistration.objects.all().select_related('event', 'user').order_by('-registration_date')

    q_search = request.GET.get('search', '').strip()
    q_event = request.GET.get('event_id', '').strip()
    q_status = request.GET.get('status', '').strip()

    if q_search:
        registrations = registrations.filter(
            models.Q(user__username__icontains=q_search) |
            models.Q(user__first_name__icontains=q_search) |
            models.Q(user__last_name__icontains=q_search) |
            models.Q(user__email__icontains=q_search)
        )
    
    if q_event:
        registrations = registrations.filter(event_id=q_event)

    if q_status:
        registrations = registrations.filter(attendance_status=q_status)

    events_list = Event.objects.all().order_by('-date')

    total_registered = registrations.filter(attendance_status='REGISTERED').count()
    total_attended = registrations.filter(attendance_status='ATTENDED').count()
    total_absent = registrations.filter(attendance_status='ABSENT').count()
    total_cancelled = registrations.filter(attendance_status='CANCELLED').count()
    grand_total = registrations.count()

    paginator = Paginator(registrations, 15)
    page_number = request.GET.get('page')
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    query_params = request.GET.copy()
    if 'page' in query_params:
        query_params.pop('page')
    query_string = query_params.urlencode()

    edit_forms = {}
    for reg in page_obj:
        edit_forms[reg.id] = EventRegistrationForm(instance=reg)

    context = {
        'page_obj': page_obj,
        'events_list': events_list,
        'edit_forms': edit_forms,
        'q_search': q_search,
        'q_event': q_event,
        'q_status': q_status,
        'query_string': query_string,
        'total_registered': total_registered,
        'total_attended': total_attended,
        'total_absent': total_absent,
        'total_cancelled': total_cancelled,
        'grand_total': grand_total,
        'status_choices': EventRegistration.STATUS_CHOICES,
    }
    return render(request, 'events/admin_participants.html', context)


@admin_required
def admin_mark_attendance(request, registration_id):
    try:
        reg = EventRegistration.objects.get(id=registration_id)
    except EventRegistration.DoesNotExist:
        messages.error(request, "Registration not found.")
        return redirect('admin_event_participants')

    if request.method == 'POST':
        form = EventRegistrationForm(request.POST, instance=reg)
        if form.is_valid():
            reg_instance = form.save(commit=False)
            if reg_instance.attendance_status == 'ATTENDED' and not reg.check_in_time:
                reg_instance.check_in_time = timezone.now()
            elif reg_instance.attendance_status != 'ATTENDED':
                reg_instance.check_in_time = None
            reg_instance.save()
            messages.success(request, f"Attendance status updated for {reg.user.username}!")
        else:
            messages.error(request, "Please correct the form errors.")

    return redirect('admin_event_participants')


@admin_required
def admin_delete_registration(request, registration_id):
    if request.method == 'POST':
        try:
            reg = EventRegistration.objects.get(id=registration_id)
            username = reg.user.username
            event_title = reg.event.title
            reg.delete()
            messages.success(request, f"Deleted registration for {username} from {event_title}.")
        except EventRegistration.DoesNotExist:
            messages.error(request, "Registration record not found.")

    return redirect('admin_event_participants')


@admin_required
def admin_export_participants(request):
    registrations = EventRegistration.objects.all().select_related('event', 'user').order_by('-registration_date')
    
    q_search = request.GET.get('search', '').strip()
    q_event = request.GET.get('event_id', '').strip()
    q_status = request.GET.get('status', '').strip()

    if q_search:
        registrations = registrations.filter(
            models.Q(user__username__icontains=q_search) |
            models.Q(user__first_name__icontains=q_search) |
            models.Q(user__last_name__icontains=q_search) |
            models.Q(user__email__icontains=q_search)
        )
    
    if q_event:
        registrations = registrations.filter(event_id=q_event)

    if q_status:
        registrations = registrations.filter(attendance_status=q_status)

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="sams_event_participants.csv"'

    writer = csv.writer(response)
    writer.writerow(['Event Title', 'Event Date', 'Participant Username', 'Full Name', 'Email Address', 'Registration Date', 'Attendance Status', 'Check-In Time', 'Remarks'])

    for reg in registrations:
        full_name = f"{reg.user.first_name} {reg.user.last_name}".strip() or reg.user.username
        check_in = reg.check_in_time.strftime('%Y-%m-%d %H:%M:%S') if reg.check_in_time else '-'
        writer.writerow([
            reg.event.title,
            reg.event.date.strftime('%Y-%m-%d'),
            reg.user.username,
            full_name,
            reg.user.email,
            reg.registration_date.strftime('%Y-%m-%d %H:%M:%S'),
            reg.get_attendance_status_display(),
            check_in,
            reg.remarks or ''
        ])

    return response
