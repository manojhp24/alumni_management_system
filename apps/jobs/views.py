from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.utils import timezone

from apps.common.decorators import student_required, alumni_required, admin_required
from .models import Job, JobApplication
from .forms import JobForm, JobApplicationForm

@student_required
def job_list(request):
    """
    Lists all active, open jobs with searching, filtering, and pagination for students.
    """
    jobs = Job.objects.filter(status='OPEN').order_by('-created_at')
    
    # Extract unique locations for the filter select dropdown
    locations = sorted(list(filter(None, set(Job.objects.filter(status='OPEN').values_list('location', flat=True).distinct()))))
    
    # Search
    q = request.GET.get('q', '').strip()
    if q:
        jobs = jobs.filter(
            Q(title__icontains=q) |
            Q(company__icontains=q) |
            Q(skills_required__icontains=q)
        )
        
    # Filters
    job_type = request.GET.get('job_type', '').strip()
    if job_type:
        jobs = jobs.filter(job_type=job_type)
        
    location = request.GET.get('location', '').strip()
    if location:
        jobs = jobs.filter(location__iexact=location)
        
    # Pagination
    paginator = Paginator(jobs, 9) # 9 jobs per page grid
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'q': q,
        'selected_job_type': job_type,
        'selected_location': location,
        'locations': locations,
        'job_type_choices': Job.JOB_TYPE_CHOICES,
    }
    return render(request, 'placement/job_list.html', context)


@student_required
def job_detail(request, job_id):
    """
    Displays the details of a specific job, including application status if student has applied.
    """
    job = get_object_or_404(Job, id=job_id)
    student_profile = request.user.student_profile
    
    # Check if student has already applied
    application = JobApplication.objects.filter(job=job, student=student_profile).first()
    
    # Check if deadline passed
    is_deadline_passed = job.last_date < timezone.now().date()
    
    context = {
        'job': job,
        'application': application,
        'is_deadline_passed': is_deadline_passed,
    }
    return render(request, 'placement/job_detail.html', context)


@student_required
def job_apply(request, job_id):
    """
    Enables students to submit an application with resume upload and cover letter.
    """
    job = get_object_or_404(Job, id=job_id)
    student_profile = request.user.student_profile
    
    # Validation checks
    if job.status == 'CLOSED':
        messages.error(request, "This job posting has been closed.")
        return redirect('job_detail', job_id=job.id)
        
    if job.last_date < timezone.now().date():
        messages.error(request, "The deadline for applying to this job has passed.")
        return redirect('job_detail', job_id=job.id)
        
    if JobApplication.objects.filter(job=job, student=student_profile).exists():
        messages.error(request, "You have already applied for this job.")
        return redirect('job_detail', job_id=job.id)
        
    form = JobApplicationForm()
    
    if request.method == 'POST':
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.student = student_profile
            application.save()
            messages.success(request, f"Successfully applied for {job.title} at {job.company}!")
            return redirect('student_applications')
            
    context = {
        'job': job,
        'form': form,
    }
    return render(request, 'placement/job_apply.html', context)


@student_required
def student_applications(request):
    """
    Displays list of job applications submitted by the current student.
    """
    student_profile = request.user.student_profile
    applications = JobApplication.objects.filter(student=student_profile).select_related('job', 'job__posted_by__user').order_by('-applied_at')
    
    context = {
        'applications': applications,
    }
    return render(request, 'placement/student_applications.html', context)


@student_required
def job_withdraw(request, application_id):
    """
    Allows students to withdraw an application before it has been reviewed.
    """
    student_profile = request.user.student_profile
    application = get_object_or_404(JobApplication, id=application_id, student=student_profile)
    
    if application.status != 'APPLIED':
        messages.error(request, "You cannot withdraw this application as it has already been reviewed.")
        return redirect('student_applications')
        
    job_title = application.job.title
    application.delete()
    messages.success(request, f"Successfully withdrew your application for {job_title}.")
    return redirect('student_applications')


@alumni_required
def alumni_jobs_list(request):
    """
    Lists jobs posted by the logged-in alumni with application metrics.
    """
    alumni_profile = request.user.alumni_profile
    jobs = Job.objects.filter(posted_by=alumni_profile).annotate(app_count=Count('applications')).order_by('-created_at')
    
    context = {
        'jobs': jobs,
    }
    return render(request, 'placement/alumni_jobs.html', context)


@alumni_required
def job_create(request):
    """
    Renders and processes form for alumni to post new opportunities.
    """
    alumni_profile = request.user.alumni_profile
    form = JobForm()
    
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = alumni_profile
            job.save()
            messages.success(request, "Job posting created successfully!")
            return redirect('alumni_jobs_list')
            
    context = {
        'form': form,
        'title': "Post Job Opportunity",
    }
    return render(request, 'placement/job_form.html', context)


@alumni_required
def job_edit(request, job_id):
    """
    Enables alumni to edit details of their own job postings.
    """
    alumni_profile = request.user.alumni_profile
    job = get_object_or_404(Job, id=job_id)
    
    if job.posted_by != alumni_profile:
        raise PermissionDenied("You do not have permission to edit this job posting.")
        
    form = JobForm(instance=job)
    
    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, "Job posting updated successfully!")
            return redirect('alumni_jobs_list')
            
    context = {
        'form': form,
        'title': "Edit Job Posting",
    }
    return render(request, 'placement/job_form.html', context)


@alumni_required
def job_delete(request, job_id):
    """
    Allows alumni to delete their own job postings.
    """
    alumni_profile = request.user.alumni_profile
    job = get_object_or_404(Job, id=job_id)
    
    if job.posted_by != alumni_profile:
        raise PermissionDenied("You do not have permission to delete this job posting.")
        
    job.delete()
    messages.success(request, "Job posting deleted successfully.")
    return redirect('alumni_jobs_list')


@alumni_required
def alumni_applications_list(request, job_id):
    """
    Displays the list of candidates who applied for the alumni's posting.
    """
    alumni_profile = request.user.alumni_profile
    job = get_object_or_404(Job, id=job_id)
    
    if job.posted_by != alumni_profile:
        raise PermissionDenied("You do not have permission to view candidate applications for this posting.")
        
    applications = job.applications.select_related('student', 'student__user').order_by('-applied_at')
    
    context = {
        'job': job,
        'applications': applications,
    }
    return render(request, 'placement/candidate_list.html', context)


@alumni_required
def alumni_application_update_status(request, application_id, new_status):
    """
    Updates status of candidate application (e.g. Shortlisted, Rejected, Hired).
    """
    alumni_profile = request.user.alumni_profile
    application = get_object_or_404(JobApplication, id=application_id)
    
    if application.job.posted_by != alumni_profile:
        raise PermissionDenied("You do not have permission to modify this candidate's application.")
        
    if new_status.upper() in dict(JobApplication.STATUS_CHOICES):
        application.status = new_status.upper()
        application.save()
        messages.success(request, f"Updated application status for {application.student.user.username} to {application.get_status_display()}.")
    else:
        messages.error(request, "Invalid status choice.")
        
    return redirect('alumni_applications_list', job_id=application.job.id)


@alumni_required
def alumni_close_job(request, job_id):
    """
    Closes a job posting (toggles status to CLOSED).
    """
    alumni_profile = request.user.alumni_profile
    job = get_object_or_404(Job, id=job_id)
    
    if job.posted_by != alumni_profile:
        raise PermissionDenied("You do not have permission to close this job posting.")
        
    job.status = 'CLOSED'
    job.save()
    messages.success(request, f"Successfully closed job posting '{job.title}'.")
    return redirect('alumni_jobs_list')


@admin_required
def admin_jobs_list(request):
    """
    Displays all job postings in the system with management options for Administrators.
    """
    jobs = Job.objects.select_related('posted_by__user').annotate(app_count=Count('applications')).order_by('-created_at')
    
    # Search and Filters
    q = request.GET.get('q', '').strip()
    if q:
        jobs = jobs.filter(
            Q(title__icontains=q) |
            Q(company__icontains=q) |
            Q(posted_by__user__username__icontains=q)
        )
        
    status_filter = request.GET.get('status', '').strip()
    if status_filter:
        jobs = jobs.filter(status=status_filter)
        
    context = {
        'jobs': jobs,
        'q': q,
        'selected_status': status_filter,
    }
    return render(request, 'placement/admin_jobs.html', context)


@admin_required
def admin_job_delete(request, job_id):
    """
    Enables administrators to delete any job posting in the system.
    """
    job = get_object_or_404(Job, id=job_id)
    job.delete()
    messages.success(request, f"Job posting '{job.title}' deleted successfully by administrator.")
    return redirect('admin_jobs_list')


@admin_required
def admin_applications_list(request):
    """
    Displays all job applications submitted in the system.
    """
    applications = JobApplication.objects.select_related('job', 'student__user', 'job__posted_by__user').order_by('-applied_at')
    
    # Filters
    status_filter = request.GET.get('status', '').strip()
    if status_filter:
        applications = applications.filter(status=status_filter)
        
    context = {
        'applications': applications,
        'selected_status': status_filter,
    }
    return render(request, 'placement/admin_applications.html', context)
