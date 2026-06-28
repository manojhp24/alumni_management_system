from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
import datetime

from apps.profiles.models import StudentProfile, AlumniProfile
from apps.events.models import Event, EventRegistration
from apps.notices.models import Notice
from apps.feedback.models import Feedback
from apps.communication.models import CommunicationRequest
from apps.jobs.models import Job, JobApplication
from apps.settings_app.models import (
    Department, Batch, Course, Company, JobCategory, EventCategory, SystemSetting
)

from django.core.files.uploadedfile import SimpleUploadedFile
from apps.dashboard.services import (
    get_student_profile_completion,
    get_alumni_profile_completion,
    get_admin_dashboard_stats,
    get_admin_chart_data,
    get_student_dashboard_stats,
    get_alumni_dashboard_stats
)

class ReportsDashboardTests(TestCase):
    def setUp(self):
        # Create users
        self.admin_user = User.objects.create_superuser(username='admin_user', password='password123', email='admin@sams.com')
        
        self.student_user = User.objects.create_user(username='student_user', password='password123', email='student@sams.com')
        self.student_user.first_name = "Jane"
        self.student_user.last_name = "Doe"
        self.student_user.save()
        self.student_profile = StudentProfile.objects.create(
            user=self.student_user, usn='4MH20CS001', department='CSE', batch='2020-2024', phone='9876543210'
        )
        
        self.alumni_user = User.objects.create_user(username='alumni_user', password='password123', email='alumni@sams.com')
        self.alumni_user.first_name = "John"
        self.alumni_user.last_name = "Smith"
        self.alumni_user.save()
        self.alumni_profile = AlumniProfile.objects.create(
            user=self.alumni_user, department='CSE', graduation_year=2024, company='Google', designation='SWE', phone='9876543211', approval_status='APPROVED'
        )

        # Create Notice
        self.notice = Notice.objects.create(
            title="General Announcement",
            content="Welcome to SAMS portal",
            target_audience="ALL",
            created_by=self.admin_user
        )

        # Create Event
        self.event = Event.objects.create(
            title="Alumni Meet 2026",
            description="Annual alumni meet",
            date=timezone.now().date() + datetime.timedelta(days=5),
            time=datetime.time(10, 0),
            venue="Seminar Hall",
            created_by=self.admin_user
        )

        # Register Student for Event
        self.registration = EventRegistration.objects.create(
            event=self.event,
            user=self.student_user,
            attendance_status="REGISTERED"
        )

        # Create Feedback
        self.feedback = Feedback.objects.create(
            user=self.student_user,
            subject="Great Portal",
            message="SAMS dashboard looks amazing",
            status="PENDING"
        )

        # Create Communication Request
        self.comm_request = CommunicationRequest.objects.create(
            student=self.student_profile,
            alumni=self.alumni_profile,
            subject="Mentorship slot",
            message="Hi John, looking for mentorship.",
            status="PENDING"
        )

    def test_profile_completion_calculations(self):
        # Student profile check
        # Jane has first_name, last_name, email, usn, department, batch, phone -> 7/9 fields set. Profile pic, bio are missing.
        # 7 / 9 is ~77%
        student_pct = get_student_profile_completion(self.student_profile)
        self.assertEqual(student_pct, 77)

        # Complete student profile
        self.student_profile.bio = "An enthusiastic developer"
        self.student_profile.profile_picture = "dummy.jpg"
        self.student_profile.save()
        student_pct_full = get_student_profile_completion(self.student_profile)
        self.assertEqual(student_pct_full, 100)

        # Alumni profile check
        # John has graduation_year, department, phone, company, designation, first_name, last_name, email -> 8/12 fields set.
        # 8 / 12 is ~66%
        alumni_pct = get_alumni_profile_completion(self.alumni_profile)
        self.assertEqual(alumni_pct, 66)

    def test_admin_dashboard_stats_and_charts_service(self):
        stats = get_admin_dashboard_stats()
        self.assertEqual(stats['total_students'], 1)
        self.assertEqual(stats['total_alumni'], 1)
        self.assertEqual(stats['total_events'], 1)
        self.assertEqual(stats['total_feedback'], 1)
        self.assertEqual(stats['total_communication_requests'], 1)
        self.assertEqual(stats['total_event_registrations'], 1)

        chart_data = get_admin_chart_data()
        self.assertIn('CSE', chart_data['alumni_by_dept']['labels'])
        self.assertEqual(chart_data['alumni_by_dept']['data'][0], 1)
        self.assertIn('2024', chart_data['alumni_by_year']['labels'])
        self.assertIn('Google', chart_data['alumni_by_company']['labels'])
        self.assertIn('Pending', chart_data['feedback_status']['labels'])

    def test_student_and_alumni_dashboard_stats_services(self):
        student_stats = get_student_dashboard_stats(self.student_user)
        self.assertEqual(student_stats['total_events_registered'], 1)
        self.assertEqual(student_stats['communication_requests_sent'], 1)
        self.assertEqual(len(student_stats['upcoming_events']), 1)
        self.assertEqual(len(student_stats['latest_notices']), 1)

        alumni_stats = get_alumni_dashboard_stats(self.alumni_user)
        self.assertEqual(alumni_stats['communication_requests_received'], 1)
        self.assertEqual(len(alumni_stats['upcoming_events']), 1)

    def test_admin_reports_and_filtering_views(self):
        self.client.login(username='admin_user', password='password123')
        
        # Access Student Registration Report
        url = reverse('admin_reports')
        response = self.client.get(url, {'report_type': 'student_registration'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['rows']), 1)
        self.assertEqual(response.context['rows'][0][0], 'student_user')

        # Filter by department CSE (match)
        response_filtered = self.client.get(url, {'report_type': 'student_registration', 'department': 'CSE'})
        self.assertEqual(len(response_filtered.context['rows']), 1)

        # Filter by department ECE (no match)
        response_filtered_empty = self.client.get(url, {'report_type': 'student_registration', 'department': 'ECE'})
        self.assertEqual(len(response_filtered_empty.context['rows']), 0)

        # Access Alumni Registration Report
        response_alumni = self.client.get(url, {'report_type': 'alumni_registration'})
        self.assertEqual(response_alumni.status_code, 200)
        self.assertEqual(len(response_alumni.context['rows']), 1)

        # Event Participation Report
        response_events = self.client.get(url, {'report_type': 'event_participation'})
        self.assertEqual(response_events.status_code, 200)
        self.assertEqual(len(response_events.context['rows']), 1)

    def test_admin_reports_export_formats(self):
        self.client.login(username='admin_user', password='password123')
        url = reverse('admin_reports')

        # CSV Export
        response_csv = self.client.get(url, {'report_type': 'student_registration', 'export': 'csv'})
        self.assertEqual(response_csv.status_code, 200)
        self.assertEqual(response_csv['Content-Type'], 'text/csv')
        self.assertIn('student_registration_report.csv', response_csv['Content-Disposition'])

        # Excel Export
        response_excel = self.client.get(url, {'report_type': 'student_registration', 'export': 'excel'})
        self.assertEqual(response_excel.status_code, 200)
        self.assertEqual(response_excel['Content-Type'], 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')

        # PDF Export
        response_pdf = self.client.get(url, {'report_type': 'student_registration', 'export': 'pdf'})
        self.assertEqual(response_pdf.status_code, 200)
        self.assertEqual(response_pdf['Content-Type'], 'application/pdf')

    def test_dashboard_and_reports_access_permissions(self):
        url_reports = reverse('admin_reports')
        url_admin_db = reverse('admin_dashboard')

        # 1. Anonymous user redirect
        response = self.client.get(url_reports)
        self.assertEqual(response.status_code, 302)

        # 2. Student user access denied to admin reports
        self.client.login(username='student_user', password='password123')
        response = self.client.get(url_reports)
        self.assertEqual(response.status_code, 302) # Redirects to student dashboard

        response_db = self.client.get(url_admin_db)
        self.assertEqual(response_db.status_code, 302)

        # 3. Alumni user access denied
        self.client.login(username='alumni_user', password='password123')
        response = self.client.get(url_reports)
        self.assertEqual(response.status_code, 302)

        # 4. Admin user access allowed
        self.client.login(username='admin_user', password='password123')
        response = self.client.get(url_reports)
        self.assertEqual(response.status_code, 200)


class JobPortalTests(TestCase):
    def setUp(self):
        # Create users
        self.student_user = User.objects.create_user(username='student_u', password='password123')
        self.student_profile = StudentProfile.objects.create(
            user=self.student_user,
            usn='1MS21CS001',
            department='CSE',
            batch='2021',
            phone='9876543210'
        )

        self.alumni_user = User.objects.create_user(username='alumni_u', password='password123')
        self.alumni_profile = AlumniProfile.objects.create(
            user=self.alumni_user,
            graduation_year=2018,
            department='ISE',
            company='Amazon',
            designation='SDE-2',
            approval_status='APPROVED'
        )

        self.other_alumni_user = User.objects.create_user(username='other_alumni_u', password='password123')
        self.other_alumni_profile = AlumniProfile.objects.create(
            user=self.other_alumni_user,
            graduation_year=2019,
            department='ISE',
            approval_status='APPROVED'
        )

        self.admin_user = User.objects.create_superuser(username='admin_u', password='password123', email='admin@sams.com')

    def test_job_create_edit_delete_by_alumni(self):
        # 1. Login as Alumni
        self.client.login(username='alumni_u', password='password123')
        
        # Create job posting
        url_create = reverse('job_create')
        data = {
            'title': 'Frontend Engineer',
            'company': 'Amazon',
            'location': 'Remote',
            'job_type': 'FULL_TIME',
            'experience_required': '2 years',
            'salary': 'Rs 12 LPA',
            'skills_required': 'React, JavaScript, CSS',
            'description': 'Help build next-gen UI components.',
            'last_date': (timezone.now() + datetime.timedelta(days=7)).date().strftime('%Y-%m-%d'),
            'status': 'OPEN'
        }
        response = self.client.post(url_create, data)
        self.assertEqual(response.status_code, 302) # Redirects to alumni_jobs_list
        
        # Verify job is created
        job = Job.objects.get(title='Frontend Engineer')
        self.assertEqual(job.posted_by, self.alumni_profile)
        self.assertEqual(job.status, 'OPEN')

        # 2. Edit job posting
        url_edit = reverse('job_edit', kwargs={'job_id': job.id})
        data['title'] = 'Lead Frontend Engineer'
        response = self.client.post(url_edit, data)
        self.assertEqual(response.status_code, 302)
        job.refresh_from_db()
        self.assertEqual(job.title, 'Lead Frontend Engineer')

        # 3. Delete job posting
        url_delete = reverse('job_delete', kwargs={'job_id': job.id})
        response = self.client.post(url_delete)
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Job.objects.filter(id=job.id).exists())

    def test_job_ownership_and_role_permissions(self):
        # Create a job posted by alumni_u
        job = Job.objects.create(
            posted_by=self.alumni_profile,
            title='Software Intern',
            company='Amazon',
            location='Bangalore',
            job_type='INTERNSHIP',
            description='Test intern role.',
            last_date=(timezone.now() + datetime.timedelta(days=7)).date(),
            status='OPEN'
        )

        # 1. Try editing/deleting using other alumni
        self.client.login(username='other_alumni_u', password='password123')
        
        url_edit = reverse('job_edit', kwargs={'job_id': job.id})
        response_edit = self.client.get(url_edit)
        self.assertEqual(response_edit.status_code, 403) # PermissionDenied

        url_delete = reverse('job_delete', kwargs={'job_id': job.id})
        response_delete = self.client.post(url_delete)
        self.assertEqual(response_delete.status_code, 403)

        # 2. Try posting/editing using Student
        self.client.login(username='student_u', password='password123')
        url_create = reverse('job_create')
        response_create = self.client.get(url_create)
        self.assertEqual(response_create.status_code, 302) # Redirects to student dashboard

    def test_job_application_submission_and_rules(self):
        # Create a job
        job = Job.objects.create(
            posted_by=self.alumni_profile,
            title='QA Engineer',
            company='Amazon',
            location='Bangalore',
            job_type='FULL_TIME',
            description='Test QA role.',
            last_date=(timezone.now() + datetime.timedelta(days=7)).date(),
            status='OPEN'
        )

        # 1. Login as Student and apply
        self.client.login(username='student_u', password='password123')
        
        # Mock resume file upload
        resume_file = SimpleUploadedFile("resume.pdf", b"pdf content", content_type="application/pdf")
        
        url_apply = reverse('job_apply', kwargs={'job_id': job.id})
        data = {
            'resume': resume_file,
            'cover_letter': 'Excited to apply!'
        }
        response = self.client.post(url_apply, data)
        self.assertEqual(response.status_code, 302) # Redirects to student_applications
        
        # Verify application created
        app = JobApplication.objects.get(job=job, student=self.student_profile)
        self.assertEqual(app.status, 'APPLIED')
        self.assertEqual(app.cover_letter, 'Excited to apply!')
        self.assertTrue(app.resume.name.startswith('resumes/resume'))

        # 2. Prevent duplicate application
        response_dup = self.client.post(url_apply, data)
        self.assertEqual(response_dup.status_code, 302) # Redirects to job_detail
        self.assertEqual(JobApplication.objects.filter(job=job, student=self.student_profile).count(), 1)

        # Cleanup
        if app.resume:
            app.resume.delete(save=False)

    def test_apply_blocked_after_deadline_or_when_closed(self):
        # Create an expired job
        expired_job = Job.objects.create(
            posted_by=self.alumni_profile,
            title='Expired Job',
            company='Amazon',
            location='Bangalore',
            job_type='FULL_TIME',
            description='Test expired.',
            last_date=(timezone.now() - datetime.timedelta(days=1)).date(),
            status='OPEN'
        )

        # Create a closed job
        closed_job = Job.objects.create(
            posted_by=self.alumni_profile,
            title='Closed Job',
            company='Amazon',
            location='Bangalore',
            job_type='FULL_TIME',
            description='Test closed.',
            last_date=(timezone.now() + datetime.timedelta(days=7)).date(),
            status='CLOSED'
        )

        self.client.login(username='student_u', password='password123')
        resume_file = SimpleUploadedFile("resume.pdf", b"pdf content", content_type="application/pdf")
        data = {'resume': resume_file, 'cover_letter': 'Interested'}

        # Try expired
        response_expired = self.client.post(reverse('job_apply', kwargs={'job_id': expired_job.id}), data)
        self.assertEqual(response_expired.status_code, 302)
        self.assertFalse(JobApplication.objects.filter(job=expired_job, student=self.student_profile).exists())

        # Try closed
        response_closed = self.client.post(reverse('job_apply', kwargs={'job_id': closed_job.id}), data)
        self.assertEqual(response_closed.status_code, 302)
        self.assertFalse(JobApplication.objects.filter(job=closed_job, student=self.student_profile).exists())

    def test_withdraw_application_before_review(self):
        job = Job.objects.create(
            posted_by=self.alumni_profile,
            title='Backend Developer',
            company='Amazon',
            location='Remote',
            job_type='FULL_TIME',
            description='Python dev role.',
            last_date=(timezone.now() + datetime.timedelta(days=7)).date(),
            status='OPEN'
        )
        resume_file = SimpleUploadedFile("resume.pdf", b"pdf content", content_type="application/pdf")
        app = JobApplication.objects.create(
            job=job,
            student=self.student_profile,
            resume=resume_file,
            cover_letter='Testing withdraw',
            status='APPLIED'
        )

        self.client.login(username='student_u', password='password123')
        url_withdraw = reverse('job_withdraw', kwargs={'application_id': app.id})

        # 1. Withdraw APPLIED status (Allowed)
        response = self.client.post(url_withdraw)
        self.assertEqual(response.status_code, 302)
        self.assertFalse(JobApplication.objects.filter(id=app.id).exists())

        # Clean up
        if app.resume:
            app.resume.delete(save=False)

        # 2. Cannot withdraw SHORTLISTED status
        resume_file2 = SimpleUploadedFile("resume2.pdf", b"pdf content", content_type="application/pdf")
        app2 = JobApplication.objects.create(
            job=job,
            student=self.student_profile,
            resume=resume_file2,
            cover_letter='Testing withdraw 2',
            status='SHORTLISTED'
        )
        url_withdraw_denied = reverse('job_withdraw', kwargs={'application_id': app2.id})
        response_denied = self.client.post(url_withdraw_denied)
        self.assertEqual(response_denied.status_code, 302) # Redirects with error message
        self.assertTrue(JobApplication.objects.filter(id=app2.id).exists())

        if app2.resume:
            app2.resume.delete(save=False)

    def test_candidate_management_by_alumni(self):
        job = Job.objects.create(
            posted_by=self.alumni_profile,
            title='Support Engineer',
            company='Amazon',
            location='Bangalore',
            job_type='FULL_TIME',
            description='Test support role.',
            last_date=(timezone.now() + datetime.timedelta(days=7)).date(),
            status='OPEN'
        )
        resume_file = SimpleUploadedFile("resume.pdf", b"pdf content", content_type="application/pdf")
        app = JobApplication.objects.create(
            job=job,
            student=self.student_profile,
            resume=resume_file,
            status='APPLIED'
        )

        self.client.login(username='alumni_u', password='password123')
        url_status = reverse('alumni_application_update_status', kwargs={'application_id': app.id, 'new_status': 'SHORTLISTED'})
        
        # Update to Shortlisted
        response = self.client.post(url_status)
        self.assertEqual(response.status_code, 302)
        app.refresh_from_db()
        self.assertEqual(app.status, 'SHORTLISTED')

        if app.resume:
            app.resume.delete(save=False)

    def test_admin_full_control(self):
        job = Job.objects.create(
            posted_by=self.alumni_profile,
            title='Hardware Dev',
            company='Amazon',
            location='Bangalore',
            job_type='FULL_TIME',
            description='Hardware design.',
            last_date=(timezone.now() + datetime.timedelta(days=7)).date(),
            status='OPEN'
        )
        resume_file = SimpleUploadedFile("resume.pdf", b"pdf content", content_type="application/pdf")
        app = JobApplication.objects.create(
            job=job,
            student=self.student_profile,
            resume=resume_file,
            status='APPLIED'
        )

        self.client.login(username='admin_u', password='password123')
        
        # Admin can view all jobs
        response_jobs = self.client.get(reverse('admin_jobs_list'))
        self.assertEqual(response_jobs.status_code, 200)
        self.assertIn(job, response_jobs.context['jobs'])

        # Admin can view all applications
        response_apps = self.client.get(reverse('admin_applications_list'))
        self.assertEqual(response_apps.status_code, 200)
        self.assertIn(app, response_apps.context['applications'])

        # Admin can delete any job
        response_delete = self.client.post(reverse('admin_job_delete', kwargs={'job_id': job.id}))
        self.assertEqual(response_delete.status_code, 302)
        self.assertFalse(Job.objects.filter(id=job.id).exists())

        if app.resume:
            app.resume.delete(save=False)


class SystemSettingsTests(TestCase):
    def setUp(self):
        # Create users
        self.admin_user = User.objects.create_superuser(username='admin_set', password='password123', email='admin@sams.com')
        self.student_user = User.objects.create_user(username='student_set', password='password123')
        self.student_profile = StudentProfile.objects.create(
            user=self.student_user,
            usn='1MS21CS009',
            department='CSE',
            batch='2021',
            phone='9876543210'
        )

    def test_settings_dashboard_access_and_permissions(self):
        # 1. Anonymous access redirected
        url = reverse('admin_settings_dashboard')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)

        # 2. Student access redirected
        self.client.login(username='student_set', password='password123')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 302)

        # 3. Admin access allowed
        self.client.login(username='admin_set', password='password123')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_global_settings_update(self):
        self.client.login(username='admin_set', password='password123')
        
        # Test update singleton settings
        url = reverse('admin_settings_update')
        data = {
            'college_name': 'MIT Engineering Mysore',
            'academic_year': '2026-2027',
            'max_upload_size': 10,
            'allowed_file_types': 'pdf,doc,docx',
            'pagination_size': 20,
            'date_format': 'Y-m-d',
            'time_zone': 'Asia/Kolkata',
            'maintenance_mode': False
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302) # Redirects to settings dashboard
        
        # Verify settings updated
        settings = SystemSetting.get_settings()
        self.assertEqual(settings.college_name, 'MIT Engineering Mysore')
        self.assertEqual(settings.max_upload_size, 10)

    def test_master_data_crud_departments(self):
        self.client.login(username='admin_set', password='password123')

        # Create department
        url_create = reverse('admin_department_create')
        data = {'code': 'ME', 'name': 'Mechanical Engineering', 'is_active': True}
        response = self.client.post(url_create, data)
        self.assertEqual(response.status_code, 302)
        
        dept = Department.objects.get(code='ME')
        self.assertEqual(dept.name, 'Mechanical Engineering')

        # Edit department
        url_edit = reverse('admin_department_edit', kwargs={'id': dept.id})
        data['name'] = 'Mech Engineering'
        response = self.client.post(url_edit, data)
        self.assertEqual(response.status_code, 302)
        dept.refresh_from_db()
        self.assertEqual(dept.name, 'Mech Engineering')

        # Toggle Active
        url_toggle = reverse('admin_department_toggle', kwargs={'id': dept.id})
        response = self.client.post(url_toggle)
        self.assertEqual(response.status_code, 302)
        dept.refresh_from_db()
        self.assertFalse(dept.is_active)

        # Delete department
        url_delete = reverse('admin_department_delete', kwargs={'id': dept.id})
        response = self.client.post(url_delete)
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Department.objects.filter(code='ME').exists())

    def test_master_data_crud_batches_and_courses(self):
        self.client.login(username='admin_set', password='password123')

        # 1. Batch Create
        url_batch_create = reverse('admin_batch_create')
        response = self.client.post(url_batch_create, {'name': '2023-2027'})
        self.assertEqual(response.status_code, 302)
        batch = Batch.objects.get(name='2023-2027')
        self.assertTrue(Batch.objects.filter(name='2023-2027').exists())

        # 2. Course Create
        dept = Department.objects.create(code='CV', name='Civil Engineering')
        url_course_create = reverse('admin_course_create')
        response = self.client.post(url_course_create, {'code': 'CV201', 'name': 'Surveying', 'department': dept.id})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Course.objects.filter(code='CV201').exists())

    def test_maintenance_mode_activation(self):
        # Enable maintenance mode
        settings = SystemSetting.get_settings()
        settings.maintenance_mode = True
        settings.save()

        # 1. Student access blocked with 503
        self.client.login(username='student_set', password='password123')
        response = self.client.get(reverse('student_dashboard'))
        self.assertEqual(response.status_code, 503)

        # 2. Admin access bypass allowed
        self.client.login(username='admin_set', password='password123')
        response = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(response.status_code, 200)

        # Disable maintenance mode back
        settings.maintenance_mode = False
        settings.save()

    def test_user_management_toggle_and_reset(self):
        self.client.login(username='admin_set', password='password123')

        # Toggle Active
        url_active = reverse('admin_user_toggle_active', kwargs={'user_id': self.student_user.id})
        response = self.client.post(url_active)
        self.assertEqual(response.status_code, 302)
        self.student_user.refresh_from_db()
        self.assertFalse(self.student_user.is_active)

        # Toggle back
        self.client.post(url_active)
        self.student_user.refresh_from_db()
        self.assertTrue(self.student_user.is_active)

        # Reset Password
        url_reset = reverse('admin_user_reset_password', kwargs={'user_id': self.student_user.id})
        response = self.client.post(url_reset)
        self.assertEqual(response.status_code, 302)
        
        # Verify student can login with default password
        self.client.logout()
        login_success = self.client.login(username='student_set', password='Sams@2026')
        self.assertTrue(login_success)
