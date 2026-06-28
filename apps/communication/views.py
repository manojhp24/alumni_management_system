from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db import models

from apps.common.decorators import student_required, alumni_required, admin_required
from apps.profiles.models import StudentProfile, AlumniProfile
from apps.accounts.views import redirect_logged_in_user
from .models import CommunicationRequest
from .forms import CommunicationRequestForm

@student_required
def student_requests_list(request):
    try:
        student_profile = request.user.student_profile
    except StudentProfile.DoesNotExist:
        messages.error(request, "Student profile not found.")
        return redirect('landing')

    requests_qs = CommunicationRequest.objects.filter(student=student_profile).select_related('alumni__user').order_by('-created_at')

    # Filtering
    q_status = request.GET.get('status', '').strip()
    q_type = request.GET.get('type', '').strip()
    q_search = request.GET.get('search', '').strip()

    if q_status:
        requests_qs = requests_qs.filter(status=q_status)
    if q_type:
        requests_qs = requests_qs.filter(request_type=q_type)
    if q_search:
        requests_qs = requests_qs.filter(
            models.Q(subject__icontains=q_search) |
            models.Q(alumni__user__first_name__icontains=q_search) |
            models.Q(alumni__user__last_name__icontains=q_search) |
            models.Q(alumni__user__username__icontains=q_search)
        )

    # Paginate
    paginator = Paginator(requests_qs, 12)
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
        'q_status': q_status,
        'q_type': q_type,
        'q_search': q_search,
        'query_string': query_string,
        'type_choices': CommunicationRequest.TYPE_CHOICES,
        'status_choices': CommunicationRequest.STATUS_CHOICES,
    }
    return render(request, 'communication/student_requests.html', context)


@student_required
def student_send_request(request, alumni_id):
    try:
        student_profile = request.user.student_profile
    except StudentProfile.DoesNotExist:
        messages.error(request, "Student profile not found.")
        return redirect('landing')

    try:
        alumni_profile = AlumniProfile.objects.select_related('user').get(id=alumni_id, approval_status='APPROVED')
    except AlumniProfile.DoesNotExist:
        messages.error(request, "Alumni profile not found or not approved.")
        return redirect('alumni_directory')

    form = CommunicationRequestForm(student=student_profile, alumni=alumni_profile)
    if request.method == 'POST':
        form = CommunicationRequestForm(request.POST, student=student_profile, alumni=alumni_profile)
        if form.is_valid():
            comm_request = form.save(commit=False)
            comm_request.student = student_profile
            comm_request.alumni = alumni_profile
            comm_request.status = 'PENDING'
            comm_request.save()
            messages.success(request, f"Your communication request has been sent to {alumni_profile.user.username} successfully!")
            return redirect('student_requests_list')
        else:
            messages.error(request, "Please correct the errors below.")

    context = {
        'alumni': alumni_profile,
        'form': form,
    }
    return render(request, 'communication/send_request.html', context)


@student_required
def student_cancel_request(request, request_id):
    try:
        student_profile = request.user.student_profile
    except StudentProfile.DoesNotExist:
        messages.error(request, "Student profile not found.")
        return redirect('landing')

    try:
        comm_request = CommunicationRequest.objects.get(id=request_id, student=student_profile)
    except CommunicationRequest.DoesNotExist:
        messages.error(request, "Request not found.")
        return redirect('student_requests_list')

    if comm_request.status != 'PENDING':
        messages.error(request, "Only pending requests can be cancelled.")
        return redirect('student_requests_list')

    if request.method == 'POST':
        comm_request.delete()
        messages.success(request, "Mentorship request cancelled successfully.")
        return redirect('student_requests_list')

    return redirect('student_requests_list')


@alumni_required
def alumni_requests_list(request):
    try:
        alumni_profile = request.user.alumni_profile
    except AlumniProfile.DoesNotExist:
        messages.error(request, "Alumni profile not found.")
        return redirect('landing')

    requests_qs = CommunicationRequest.objects.filter(alumni=alumni_profile).select_related('student__user').order_by('-created_at')

    # Tab switching
    tab = request.GET.get('tab', 'active').strip().lower()
    if tab == 'history':
        requests_qs = requests_qs.filter(status__in=['REJECTED', 'COMPLETED'])
    else:
        requests_qs = requests_qs.filter(status__in=['PENDING', 'ACCEPTED'])

    # Filtering/Searching
    q_type = request.GET.get('type', '').strip()
    q_search = request.GET.get('search', '').strip()

    if q_type:
        requests_qs = requests_qs.filter(request_type=q_type)
    if q_search:
        requests_qs = requests_qs.filter(
            models.Q(subject__icontains=q_search) |
            models.Q(student__user__first_name__icontains=q_search) |
            models.Q(student__user__last_name__icontains=q_search) |
            models.Q(student__user__username__icontains=q_search)
        )

    # Paginate
    paginator = Paginator(requests_qs, 12)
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
        'q_type': q_type,
        'q_search': q_search,
        'query_string': query_string,
        'type_choices': CommunicationRequest.TYPE_CHOICES,
    }
    return render(request, 'communication/alumni_requests.html', context)


@alumni_required
def alumni_update_request_status(request, request_id, new_status):
    try:
        alumni_profile = request.user.alumni_profile
    except AlumniProfile.DoesNotExist:
        messages.error(request, "Alumni profile not found.")
        return redirect('landing')

    try:
        comm_request = CommunicationRequest.objects.get(id=request_id, alumni=alumni_profile)
    except CommunicationRequest.DoesNotExist:
        messages.error(request, "Request not found.")
        return redirect('alumni_requests_list')

    if request.method == 'POST':
        new_status = new_status.upper()
        if new_status not in ['ACCEPTED', 'REJECTED', 'COMPLETED']:
            messages.error(request, "Invalid status choice.")
            return redirect('alumni_requests_list')

        # Status transition validation
        if new_status == 'ACCEPTED' and comm_request.status == 'PENDING':
            comm_request.status = 'ACCEPTED'
            comm_request.save()
            messages.success(request, "Request accepted! You can now communicate with the student.")
        elif new_status == 'REJECTED' and comm_request.status == 'PENDING':
            comm_request.status = 'REJECTED'
            comm_request.save()
            messages.warning(request, "Request rejected.")
        elif new_status == 'COMPLETED' and comm_request.status == 'ACCEPTED':
            comm_request.status = 'COMPLETED'
            comm_request.save()
            messages.success(request, "Request marked as completed successfully!")
        else:
            messages.error(request, f"Cannot change status from {comm_request.status} to {new_status}.")

    return redirect('alumni_requests_list')


@admin_required
def admin_requests_list(request):
    requests_qs = CommunicationRequest.objects.all().select_related('student__user', 'alumni__user').order_by('-created_at')

    # Filtering/Searching
    q_status = request.GET.get('status', '').strip()
    q_type = request.GET.get('type', '').strip()
    q_search = request.GET.get('search', '').strip()

    if q_status:
        requests_qs = requests_qs.filter(status=q_status)
    if q_type:
        requests_qs = requests_qs.filter(request_type=q_type)
    if q_search:
        requests_qs = requests_qs.filter(
            models.Q(subject__icontains=q_search) |
            models.Q(student__user__first_name__icontains=q_search) |
            models.Q(student__user__last_name__icontains=q_search) |
            models.Q(student__user__username__icontains=q_search) |
            models.Q(alumni__user__first_name__icontains=q_search) |
            models.Q(alumni__user__last_name__icontains=q_search) |
            models.Q(alumni__user__username__icontains=q_search)
        )

    # Paginate
    paginator = Paginator(requests_qs, 12)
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
        'q_status': q_status,
        'q_type': q_type,
        'q_search': q_search,
        'query_string': query_string,
        'type_choices': CommunicationRequest.TYPE_CHOICES,
        'status_choices': CommunicationRequest.STATUS_CHOICES,
    }
    return render(request, 'communication/admin_requests.html', context)


@admin_required
def admin_delete_request(request, request_id):
    if request.method == 'POST':
        try:
            comm_request = CommunicationRequest.objects.get(id=request_id)
            comm_request.delete()
            messages.success(request, "Mentorship request deleted successfully.")
        except CommunicationRequest.DoesNotExist:
            messages.error(request, "Request not found.")
    return redirect('admin_requests_list')


@login_required
def request_detail(request, request_id):
    try:
        comm_request = CommunicationRequest.objects.select_related('student__user', 'alumni__user').get(id=request_id)
    except CommunicationRequest.DoesNotExist:
        messages.error(request, "Request not found.")
        if request.user.is_superuser or request.user.is_staff:
            return redirect('admin_requests_list')
        elif hasattr(request.user, 'student_profile'):
            return redirect('student_requests_list')
        else:
            return redirect('alumni_requests_list')

    # Access control
    is_admin = request.user.is_superuser or request.user.is_staff
    is_student_owner = hasattr(request.user, 'student_profile') and comm_request.student == request.user.student_profile
    is_alumni_recipient = hasattr(request.user, 'alumni_profile') and comm_request.alumni == request.user.alumni_profile

    if not (is_admin or is_student_owner or is_alumni_recipient):
        messages.error(request, "Access denied. You do not have permission to view this request.")
        return redirect_logged_in_user(request.user)

    context = {
        'req': comm_request,
        'is_admin': is_admin,
        'is_student': is_student_owner,
        'is_alumni': is_alumni_recipient,
    }
    return render(request, 'communication/request_detail.html', context)
