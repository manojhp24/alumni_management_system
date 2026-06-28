import datetime
from django.shortcuts import render
from django.db.models import Q, Count

from apps.common.decorators import admin_required
from apps.profiles.models import StudentProfile, AlumniProfile
from apps.events.models import Event, EventRegistration
from apps.feedback.models import Feedback
from apps.communication.models import CommunicationRequest
from apps.core.utils import export_to_csv, export_to_excel, export_to_pdf

@admin_required
def admin_reports_view(request):
    """
    Renders SAMS Admin Reports page and handles exporting.
    """
    # Unique values for filter dropdowns
    departments = StudentProfile.objects.values_list('department', flat=True).distinct()
    departments = list(filter(None, departments))
    # Combine with alumni departments
    alumni_depts = AlumniProfile.objects.values_list('department', flat=True).distinct()
    alumni_depts = list(filter(None, alumni_depts))
    departments = sorted(list(set(departments + alumni_depts)))
    
    batches = sorted(list(filter(None, set(StudentProfile.objects.values_list('batch', flat=True).distinct()))))
    grad_years = sorted(list(filter(None, set(AlumniProfile.objects.values_list('graduation_year', flat=True).distinct()))))
    events = Event.objects.all().order_by('-date')
    
    # Selected filters from request
    report_type = request.GET.get('report_type', 'student_registration')
    dept_filter = request.GET.get('department', '').strip()
    batch_filter = request.GET.get('batch', '').strip()
    year_filter = request.GET.get('graduation_year', '').strip()
    company_filter = request.GET.get('company', '').strip()
    event_filter = request.GET.get('event_id', '').strip()
    start_date_str = request.GET.get('start_date', '').strip()
    end_date_str = request.GET.get('end_date', '').strip()
    
    # Parse dates
    start_date = None
    end_date = None
    if start_date_str:
        try:
            start_date = datetime.datetime.strptime(start_date_str, "%Y-%m-%d").date()
        except ValueError:
            pass
    if end_date_str:
        try:
            end_date = datetime.datetime.strptime(end_date_str, "%Y-%m-%d").date()
        except ValueError:
            pass
            
    # Compile Report
    headers = []
    rows = []
    title = ""
    filename = ""
    
    if report_type == 'student_registration':
        title = "Student Registration Report"
        filename = "student_registration_report"
        headers = ["Username", "Email", "USN", "Department", "Batch", "Phone", "Date Joined"]
        
        qs = StudentProfile.objects.select_related('user').all()
        if dept_filter:
            qs = qs.filter(department=dept_filter)
        if batch_filter:
            qs = qs.filter(batch=batch_filter)
        if start_date:
            qs = qs.filter(user__date_joined__date__gte=start_date)
        if end_date:
            qs = qs.filter(user__date_joined__date__lte=end_date)
            
        for profile in qs.order_by('user__date_joined'):
            rows.append([
                profile.user.username,
                profile.user.email,
                profile.usn,
                profile.department,
                profile.batch,
                profile.phone,
                profile.user.date_joined.strftime('%Y-%m-%d %H:%M') if profile.user.date_joined else ""
            ])
            
    elif report_type == 'alumni_registration':
        title = "Alumni Registration Report"
        filename = "alumni_registration_report"
        headers = ["Username", "Email", "Graduation Year", "Department", "Company", "Designation", "Phone", "Status", "Date Joined"]
        
        qs = AlumniProfile.objects.select_related('user').all()
        if dept_filter:
            qs = qs.filter(department=dept_filter)
        if year_filter:
            qs = qs.filter(graduation_year=year_filter)
        if company_filter:
            qs = qs.filter(company__icontains=company_filter)
        if start_date:
            qs = qs.filter(user__date_joined__date__gte=start_date)
        if end_date:
            qs = qs.filter(user__date_joined__date__lte=end_date)
            
        for profile in qs.order_by('user__date_joined'):
            rows.append([
                profile.user.username,
                profile.user.email,
                profile.graduation_year,
                profile.department or "-",
                profile.company or "-",
                profile.designation or "-",
                profile.phone,
                profile.approval_status,
                profile.user.date_joined.strftime('%Y-%m-%d %H:%M') if profile.user.date_joined else ""
            ])
            
    elif report_type == 'department_alumni':
        title = "Department-wise Alumni Report"
        filename = "department_wise_alumni_report"
        headers = ["Department", "Alumni Count"]
        
        qs = AlumniProfile.objects.filter(approval_status='APPROVED')
        if year_filter:
            qs = qs.filter(graduation_year=year_filter)
        if company_filter:
            qs = qs.filter(company__icontains=company_filter)
        if start_date:
            qs = qs.filter(user__date_joined__date__gte=start_date)
        if end_date:
            qs = qs.filter(user__date_joined__date__lte=end_date)
            
        grouped = qs.values('department').annotate(count=Count('id')).order_by('-count')
        for item in grouped:
            rows.append([
                item['department'] or "Not Specified",
                item['count']
            ])
            
    elif report_type == 'batch_alumni':
        title = "Batch-wise Alumni Report"
        filename = "batch_wise_alumni_report"
        headers = ["Graduation Year", "Alumni Count"]
        
        qs = AlumniProfile.objects.filter(approval_status='APPROVED')
        if dept_filter:
            qs = qs.filter(department=dept_filter)
        if company_filter:
            qs = qs.filter(company__icontains=company_filter)
        if start_date:
            qs = qs.filter(user__date_joined__date__gte=start_date)
        if end_date:
            qs = qs.filter(user__date_joined__date__lte=end_date)
            
        grouped = qs.values('graduation_year').annotate(count=Count('id')).order_by('graduation_year')
        for item in grouped:
            rows.append([
                item['graduation_year'],
                item['count']
            ])
            
    elif report_type == 'company_alumni':
        title = "Company-wise Alumni Report"
        filename = "company_wise_alumni_report"
        headers = ["Company", "Alumni Count"]
        
        qs = AlumniProfile.objects.filter(approval_status='APPROVED').exclude(company__isnull=True).exclude(company='')
        if dept_filter:
            qs = qs.filter(department=dept_filter)
        if year_filter:
            qs = qs.filter(graduation_year=year_filter)
        if start_date:
            qs = qs.filter(user__date_joined__date__gte=start_date)
        if end_date:
            qs = qs.filter(user__date_joined__date__lte=end_date)
            
        grouped = qs.values('company').annotate(count=Count('id')).order_by('-count')
        for item in grouped:
            rows.append([
                item['company'],
                item['count']
            ])
            
    elif report_type == 'event_participation':
        title = "Event Participation Report"
        filename = "event_participation_report"
        headers = ["Event Title", "Participant", "Role", "Registration Date", "Status", "Remarks"]
        
        qs = EventRegistration.objects.select_related('event', 'user', 'user__student_profile', 'user__alumni_profile').all()
        if event_filter:
            qs = qs.filter(event_id=event_filter)
        if dept_filter:
            qs = qs.filter(Q(user__student_profile__department=dept_filter) | Q(user__alumni_profile__department=dept_filter))
        if batch_filter:
            qs = qs.filter(user__student_profile__batch=batch_filter)
        if year_filter:
            qs = qs.filter(user__alumni_profile__graduation_year=year_filter)
        if start_date:
            qs = qs.filter(registration_date__date__gte=start_date)
        if end_date:
            qs = qs.filter(registration_date__date__lte=end_date)
            
        for reg in qs.order_by('-registration_date'):
            role = "Student" if hasattr(reg.user, 'student_profile') else ("Alumni" if hasattr(reg.user, 'alumni_profile') else "Admin")
            rows.append([
                reg.event.title,
                reg.user.username,
                role,
                reg.registration_date.strftime('%Y-%m-%d %H:%M') if reg.registration_date else "",
                reg.attendance_status,
                reg.remarks or "-"
            ])
            
    elif report_type == 'feedback':
        title = "Feedback Report"
        filename = "feedback_report"
        headers = ["Submitted By", "Role", "Subject", "Category", "Message", "Status", "Admin Remarks", "Created At"]
        
        qs = Feedback.objects.select_related('user', 'user__student_profile', 'user__alumni_profile').all()
        if dept_filter:
            qs = qs.filter(Q(user__student_profile__department=dept_filter) | Q(user__alumni_profile__department=dept_filter))
        if start_date:
            qs = qs.filter(created_at__date__gte=start_date)
        if end_date:
            qs = qs.filter(created_at__date__lte=end_date)
            
        for fb in qs.order_by('-created_at'):
            role = "Student" if hasattr(fb.user, 'student_profile') else ("Alumni" if hasattr(fb.user, 'alumni_profile') else "Admin")
            rows.append([
                fb.user.username,
                role,
                fb.subject,
                fb.category,
                fb.message,
                fb.status,
                fb.admin_remarks or "-",
                fb.created_at.strftime('%Y-%m-%d %H:%M') if fb.created_at else ""
            ])
            
    elif report_type == 'communication_request':
        title = "Communication Request Report"
        filename = "communication_request_report"
        headers = ["Student Name", "Student USN", "Alumni Name", "Alumni Year", "Subject", "Request Type", "Status", "Created At"]
        
        qs = CommunicationRequest.objects.select_related('student', 'student__user', 'alumni', 'alumni__user').all()
        if dept_filter:
            qs = qs.filter(Q(student__department=dept_filter) | Q(alumni__department=dept_filter))
        if batch_filter:
            qs = qs.filter(student__batch=batch_filter)
        if year_filter:
            qs = qs.filter(alumni__graduation_year=year_filter)
        if start_date:
            qs = qs.filter(created_at__date__gte=start_date)
        if end_date:
            qs = qs.filter(created_at__date__lte=end_date)
            
        for req in qs.order_by('-created_at'):
            rows.append([
                req.student.user.username,
                req.student.usn,
                req.alumni.user.username,
                req.alumni.graduation_year,
                req.subject,
                req.request_type,
                req.status,
                req.created_at.strftime('%Y-%m-%d %H:%M') if req.created_at else ""
            ])

    # Handle Exports
    export_format = request.GET.get('export', '').strip().lower()
    if export_format == 'csv':
        return export_to_csv(filename, headers, rows)
    elif export_format == 'excel':
        return export_to_excel(filename, title, headers, rows)
    elif export_format == 'pdf':
        return export_to_pdf(filename, title, headers, rows)
        
    context = {
        'departments': departments,
        'batches': batches,
        'grad_years': grad_years,
        'events': events,
        'report_type': report_type,
        'headers': headers,
        'rows': rows,
        'title': title,
        'selected_dept': dept_filter,
        'selected_batch': batch_filter,
        'selected_year': year_filter,
        'selected_company': company_filter,
        'selected_event_id': event_filter,
        'selected_start_date': start_date_str,
        'selected_end_date': end_date_str,
    }
    
    return render(request, 'admin/reports.html', context)
