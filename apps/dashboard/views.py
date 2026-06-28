import json
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import logout
from django.db import models

from apps.common.decorators import student_required, alumni_required, admin_required
from apps.accounts.views import redirect_logged_in_user
from apps.profiles.models import StudentProfile, AlumniProfile
from apps.events.models import Event
from apps.feedback.models import Feedback

from .services import (
    get_student_dashboard_stats,
    get_alumni_dashboard_stats,
    get_admin_dashboard_stats,
    get_admin_chart_data
)

@student_required
def student_dashboard(request):
    """Renders the student portal dashboard with statistics and upcoming events."""
    try:
        profile = request.user.student_profile
    except StudentProfile.DoesNotExist:
        messages.error(request, "Access denied. You do not have a Student profile.")
        return redirect_logged_in_user(request.user)
    
    stats = get_student_dashboard_stats(request.user)
    context = {
        'profile': profile,
        **stats
    }
    return render(request, 'dashboards/student.html', context)

@alumni_required
def alumni_dashboard(request):
    """Renders the alumni portal dashboard with statistics and incoming requests."""
    try:
        profile = request.user.alumni_profile
    except AlumniProfile.DoesNotExist:
        messages.error(request, "Access denied. You do not have an Alumni profile.")
        return redirect_logged_in_user(request.user)
        
    if profile.approval_status != 'APPROVED':
        logout(request)
        messages.error(request, "Your account is pending approval.")
        return redirect('login')
        
    stats = get_alumni_dashboard_stats(request.user)
    context = {
        'profile': profile,
        **stats
    }
    return render(request, 'dashboards/alumni.html', context)

@admin_required
def admin_dashboard(request):
    """Renders the administrator portal dashboard with statistics, charts, and quick widgets."""
    if not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, "Access denied. Administrator privileges required.")
        return redirect_logged_in_user(request.user)
        
    # Handle inline quick-actions (approve/reject alumni)
    if request.method == 'POST':
        action = request.POST.get('action')
        alumni_id = request.POST.get('alumni_id')
        if action and alumni_id:
            try:
                profile_to_update = AlumniProfile.objects.get(id=alumni_id)
                if action == 'approve':
                    profile_to_update.approval_status = 'APPROVED'
                    profile_to_update.save()
                    messages.success(request, f"Approved account for {profile_to_update.user.username}!")
                elif action == 'reject':
                    profile_to_update.approval_status = 'REJECTED'
                    profile_to_update.save()
                    messages.warning(request, f"Rejected account for {profile_to_update.user.username}.")
                return redirect('admin_dashboard')
            except AlumniProfile.DoesNotExist:
                messages.error(request, "Alumni profile not found.")

    # Get statistics, chart data, and quick widgets
    stats = get_admin_dashboard_stats()
    chart_data = get_admin_chart_data()
    
    # Quick Dashboard Widgets (optimized with select_related)
    recent_students = StudentProfile.objects.select_related('user').order_by('-user__date_joined')[:5]
    recent_alumni = AlumniProfile.objects.select_related('user').order_by('-user__date_joined')[:5]
    recent_events = Event.objects.order_by('-created_at')[:5]
    recent_feedback = Feedback.objects.select_related('user').order_by('-created_at')[:5]
    pending_alumni = AlumniProfile.objects.select_related('user').filter(approval_status='PENDING')
    
    context = {
        **stats,
        'chart_data_json': json.dumps(chart_data),
        'recent_students': recent_students,
        'recent_alumni': recent_alumni,
        'recent_events': recent_events,
        'recent_feedback': recent_feedback,
        'pending_alumni': pending_alumni,
    }
    return render(request, 'dashboards/admin.html', context)

@admin_required
def admin_students_list(request):
    """Displays a list of all students with searching, department filtering, and batch filtering."""
    students = StudentProfile.objects.all().select_related('user')
    
    # Extract unique departments and batches for filter dropdowns
    departments = StudentProfile.objects.values_list('department', flat=True).distinct()
    batches = StudentProfile.objects.values_list('batch', flat=True).distinct()
    
    # Handle search
    q = request.GET.get('q', '').strip()
    if q:
        students = students.filter(
            models.Q(user__username__icontains=q) | 
            models.Q(user__email__icontains=q) | 
            models.Q(usn__icontains=q)
        )
        
    # Handle filters
    dept_filter = request.GET.get('department', '').strip()
    if dept_filter:
        students = students.filter(department=dept_filter)
        
    batch_filter = request.GET.get('batch', '').strip()
    if batch_filter:
        students = students.filter(batch=batch_filter)
        
    # Handle deletion
    if request.method == 'POST' and request.POST.get('action') == 'delete':
        student_id = request.POST.get('student_id')
        if student_id:
            try:
                profile = StudentProfile.objects.get(id=student_id)
                user = profile.user
                username = user.username
                user.delete() # Deletes profile as well due to CASCADE
                messages.success(request, f"Deleted student account for {username} successfully.")
                return redirect('admin_students_list')
            except StudentProfile.DoesNotExist:
                messages.error(request, "Student profile not found.")

    context = {
        'students': students,
        'departments': departments,
        'batches': batches,
        'q': q,
        'selected_dept': dept_filter,
        'selected_batch': batch_filter,
    }
    return render(request, 'dashboards/admin_students_list.html', context)

@admin_required
def admin_alumni_list(request):
    """Displays a tabbed table of alumni with approvals and deletion management."""
    alumni_list = AlumniProfile.objects.all().select_related('user')
    
    # Tab selection
    status = request.GET.get('status', 'all').strip().lower()
    if status == 'pending':
        alumni_list = alumni_list.filter(approval_status='PENDING')
    elif status == 'approved':
        alumni_list = alumni_list.filter(approval_status='APPROVED')
    elif status == 'rejected':
        alumni_list = alumni_list.filter(approval_status='REJECTED')
        
    # Search
    q = request.GET.get('q', '').strip()
    if q:
        alumni_list = alumni_list.filter(
            models.Q(user__username__icontains=q) |
            models.Q(user__email__icontains=q) |
            models.Q(company__icontains=q) |
            models.Q(designation__icontains=q)
        )
        
    # Handle actions
    if request.method == 'POST':
        action = request.POST.get('action')
        alumni_id = request.POST.get('alumni_id')
        if alumni_id:
            try:
                profile = AlumniProfile.objects.get(id=alumni_id)
                if action == 'approve':
                    profile.approval_status = 'APPROVED'
                    profile.save()
                    messages.success(request, f"Approved alumni account for {profile.user.username}.")
                elif action == 'reject':
                    profile.approval_status = 'REJECTED'
                    profile.save()
                    messages.warning(request, f"Rejected alumni account for {profile.user.username}.")
                elif action == 'delete':
                    username = profile.user.username
                    profile.user.delete()
                    messages.success(request, f"Deleted alumni account for {username} successfully.")
                return redirect(f"/dashboard/admin/alumni/?status={status}&q={q}")
            except AlumniProfile.DoesNotExist:
                messages.error(request, "Alumni profile not found.")
                
    context = {
        'alumni_list': alumni_list,
        'status': status,
        'q': q,
    }
    return render(request, 'dashboards/admin_alumni_list.html', context)
