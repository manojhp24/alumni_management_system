import datetime
from django.db.models import Count, Q
from django.db.models.functions import TruncMonth
from django.utils import timezone
from django.contrib.auth.models import User

from apps.profiles.models import StudentProfile, AlumniProfile
from apps.events.models import Event, EventRegistration
from apps.feedback.models import Feedback
from apps.communication.models import CommunicationRequest
from apps.notices.models import Notice

def get_student_profile_completion(profile):
    """
    Calculates completion percentage for a Student Profile.
    Checks 9 fields: usn, department, batch, phone, profile_picture, bio, user.first_name, user.last_name, user.email
    """
    if not profile:
        return 0
    fields = [
        profile.usn,
        profile.department,
        profile.batch,
        profile.phone,
        profile.profile_picture,
        profile.bio,
        profile.user.first_name,
        profile.user.last_name,
        profile.user.email
    ]
    completed = sum(1 for f in fields if f)
    return int((completed / len(fields)) * 100)

def get_alumni_profile_completion(profile):
    """
    Calculates completion percentage for an Alumni Profile.
    Checks 12 fields: graduation_year, department, phone, company, designation, profile_picture, bio, linkedin_url, achievements, user.first_name, user.last_name, user.email
    """
    if not profile:
        return 0
    fields = [
        profile.graduation_year,
        profile.department,
        profile.phone,
        profile.company,
        profile.designation,
        profile.profile_picture,
        profile.bio,
        profile.linkedin_url,
        profile.achievements,
        profile.user.first_name,
        profile.user.last_name,
        profile.user.email
    ]
    completed = sum(1 for f in fields if f)
    return int((completed / len(fields)) * 100)

def get_admin_dashboard_stats():
    """
    Fetches the 9 core dashboard statistics for administrators.
    """
    stats = {
        'total_students': StudentProfile.objects.count(),
        'total_alumni': AlumniProfile.objects.count(),
        'pending_alumni': AlumniProfile.objects.filter(approval_status='PENDING').count(),
        'approved_alumni': AlumniProfile.objects.filter(approval_status='APPROVED').count(),
        'rejected_alumni': AlumniProfile.objects.filter(approval_status='REJECTED').count(),
        'total_events': Event.objects.count(),
        'total_event_registrations': EventRegistration.objects.count(),
        'total_feedback': Feedback.objects.count(),
        'total_communication_requests': CommunicationRequest.objects.count(),
    }
    return stats

def get_admin_chart_data():
    """
    Computes aggregation data for the 6 admin dashboard charts.
    """
    # 1. Alumni by Department
    dept_data = AlumniProfile.objects.filter(approval_status='APPROVED') \
                                     .values('department') \
                                     .annotate(count=Count('id')) \
                                     .order_by('-count')
    alumni_by_dept = {
        'labels': [d['department'] or 'Not Specified' for d in dept_data],
        'data': [d['count'] for d in dept_data]
    }

    # 2. Alumni by Graduation Year
    year_data = AlumniProfile.objects.filter(approval_status='APPROVED') \
                                     .values('graduation_year') \
                                     .annotate(count=Count('id')) \
                                     .order_by('graduation_year')
    alumni_by_year = {
        'labels': [str(y['graduation_year']) for y in year_data],
        'data': [y['count'] for y in year_data]
    }

    # 3. Alumni by Company
    company_data = AlumniProfile.objects.filter(approval_status='APPROVED') \
                                        .exclude(company__isnull=True) \
                                        .exclude(company='') \
                                        .values('company') \
                                        .annotate(count=Count('id')) \
                                        .order_by('-count')[:10]
    alumni_by_company = {
        'labels': [c['company'] for c in company_data],
        'data': [c['count'] for c in company_data]
    }

    # 4. Monthly Registrations (Last 12 months)
    today = timezone.now()
    start_date = today - datetime.timedelta(days=365)
    monthly_data = User.objects.filter(date_joined__gte=start_date) \
                               .annotate(month=TruncMonth('date_joined')) \
                               .values('month') \
                               .annotate(count=Count('id')) \
                               .order_by('month')
    
    monthly_labels = []
    monthly_counts = []
    for entry in monthly_data:
        if entry['month']:
            monthly_labels.append(entry['month'].strftime('%b %Y'))
            monthly_counts.append(entry['count'])
            
    monthly_registrations = {
        'labels': monthly_labels,
        'data': monthly_counts
    }

    # 5. Event Participation (Top 10 events)
    event_data = Event.objects.annotate(reg_count=Count('registrations')) \
                             .values('title', 'reg_count') \
                             .order_by('-reg_count')[:10]
    event_participation = {
        'labels': [e['title'] for e in event_data],
        'data': [e['reg_count'] for e in event_data]
    }

    # 6. Feedback Status Distribution
    feedback_data = Feedback.objects.values('status') \
                                    .annotate(count=Count('id'))
    feedback_status = {
        'labels': [f['status'].capitalize() for f in feedback_data],
        'data': [f['count'] for f in feedback_data]
    }

    return {
        'alumni_by_dept': alumni_by_dept,
        'alumni_by_year': alumni_by_year,
        'alumni_by_company': alumni_by_company,
        'monthly_registrations': monthly_registrations,
        'event_participation': event_participation,
        'feedback_status': feedback_status,
    }

def get_student_dashboard_stats(user):
    """
    Retrieves statistics and summary objects for the Student Portal.
    """
    try:
        profile = user.student_profile
    except StudentProfile.DoesNotExist:
        return {}

    today = timezone.now().date()
    
    stats = {
        'profile_completion': get_student_profile_completion(profile),
        'total_events_registered': EventRegistration.objects.filter(user=user).count(),
        'upcoming_events': Event.objects.filter(date__gte=today).order_by('date')[:5],
        'communication_requests_sent': CommunicationRequest.objects.filter(student=profile).count(),
        'latest_notices': Notice.objects.filter(target_audience__in=['ALL', 'STUDENT'], is_archived=False).order_by('-created_at')[:5],
        'feedback_submitted': Feedback.objects.filter(user=user).count(),
    }
    return stats

def get_alumni_dashboard_stats(user):
    """
    Retrieves statistics and summary objects for the Alumni Portal.
    """
    try:
        profile = user.alumni_profile
    except AlumniProfile.DoesNotExist:
        return {}

    today = timezone.now().date()

    stats = {
        'profile_completion': get_alumni_profile_completion(profile),
        'communication_requests_received': CommunicationRequest.objects.filter(alumni=profile).count(),
        'total_events_registered': EventRegistration.objects.filter(user=user).count(),
        'upcoming_events': Event.objects.filter(date__gte=today).order_by('date')[:5],
        'latest_notices': Notice.objects.filter(target_audience__in=['ALL', 'ALUMNI'], is_archived=False).order_by('-created_at')[:5],
        'feedback_submitted': Feedback.objects.filter(user=user).count(),
    }
    return stats
