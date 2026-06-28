from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.db.models import Q

from apps.common.decorators import admin_required
from .models import Department, Batch, Course, Company, JobCategory, EventCategory, SystemSetting
from .forms import (
    SystemSettingForm, DepartmentForm, BatchForm, CourseForm, CompanyForm,
    JobCategoryForm, EventCategoryForm
)

@admin_required
def admin_settings_dashboard(request):
    """
    Centralized configurations console for SAMS admin.
    """
    context = {
        'dept_count': Department.objects.count(),
        'batch_count': Batch.objects.count(),
        'course_count': Course.objects.count(),
        'company_count': Company.objects.count(),
        'job_cat_count': JobCategory.objects.count(),
        'event_cat_count': EventCategory.objects.count(),
        'total_users': User.objects.count(),
        'active_users': User.objects.filter(is_active=True).count(),
        'inactive_users': User.objects.filter(is_active=False).count(),
        'settings': SystemSetting.get_settings(),
    }
    return render(request, 'settings/settings_dashboard.html', context)


@admin_required
def admin_settings_update(request):
    """
    Updates global college and system settings (singleton).
    """
    settings = SystemSetting.get_settings()
    form = SystemSettingForm(instance=settings)
    
    if request.method == 'POST':
        form = SystemSettingForm(request.POST, request.FILES, instance=settings)
        if form.is_valid():
            form.save()
            messages.success(request, "Global system settings updated successfully!")
            return redirect('admin_settings_dashboard')
            
    context = {
        'form': form,
        'settings': settings,
    }
    return render(request, 'settings/system_settings_form.html', context)


# --- User Management ---

@admin_required
def admin_users_list(request):
    """
    List, filter and search SAMS user profiles.
    """
    users = User.objects.all().order_by('-date_joined')
    
    q = request.GET.get('q', '').strip()
    if q:
        users = users.filter(
            Q(username__icontains=q) |
            Q(email__icontains=q) |
            Q(first_name__icontains=q) |
            Q(last_name__icontains=q)
        )
        
    context = {
        'users': users,
        'q': q,
    }
    return render(request, 'settings/user_list.html', context)


@admin_required
def admin_user_toggle_active(request, user_id):
    """
    Deactivates or Activates a user account.
    """
    user = get_object_or_404(User, id=user_id)
    if user == request.user:
        messages.error(request, "You cannot deactivate your own admin account.")
        return redirect('admin_users_list')
        
    user.is_active = not user.is_active
    user.save()
    status_str = "activated" if user.is_active else "deactivated"
    messages.success(request, f"User account '{user.username}' successfully {status_str}.")
    return redirect('admin_users_list')


@admin_required
def admin_user_reset_password(request, user_id):
    """
    Resets user account password to a default secure value 'Sams@2026'.
    """
    user = get_object_or_404(User, id=user_id)
    default_pw = "Sams@2026"
    user.set_password(default_pw)
    user.save()
    messages.success(request, f"Password for user '{user.username}' has been reset to default: {default_pw}")
    return redirect('admin_users_list')


# --- Master Data: Departments ---

@admin_required
def admin_department_list(request):
    depts = Department.objects.all().order_by('code')
    return render(request, 'settings/master_list.html', {
        'items': depts,
        'title': "Departments",
        'model_name': "department",
        'create_url_name': "admin_department_create"
    })

@admin_required
def admin_department_create(request):
    form = DepartmentForm()
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Department created successfully!")
            return redirect('admin_department_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Add Department", 'back_url_name': "admin_department_list"})

@admin_required
def admin_department_edit(request, id):
    dept = get_object_or_404(Department, id=id)
    form = DepartmentForm(instance=dept)
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=dept)
        if form.is_valid():
            form.save()
            messages.success(request, "Department updated successfully!")
            return redirect('admin_department_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Edit Department", 'back_url_name': "admin_department_list"})

@admin_required
def admin_department_delete(request, id):
    dept = get_object_or_404(Department, id=id)
    dept_code = dept.code
    dept.delete()
    messages.success(request, f"Department '{dept_code}' deleted successfully.")
    return redirect('admin_department_list')

@admin_required
def admin_department_toggle(request, id):
    dept = get_object_or_404(Department, id=id)
    dept.is_active = not dept.is_active
    dept.save()
    status_str = "activated" if dept.is_active else "deactivated"
    messages.success(request, f"Department '{dept.code}' status set to {status_str}.")
    return redirect('admin_department_list')


# --- Master Data: Academic Batches ---

@admin_required
def admin_batch_list(request):
    batches = Batch.objects.all().order_by('name')
    return render(request, 'settings/master_list.html', {
        'items': batches,
        'title': "Academic Batches",
        'model_name': "batch",
        'create_url_name': "admin_batch_create"
    })

@admin_required
def admin_batch_create(request):
    form = BatchForm()
    if request.method == 'POST':
        form = BatchForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Batch created successfully!")
            return redirect('admin_batch_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Add Batch", 'back_url_name': "admin_batch_list"})

@admin_required
def admin_batch_edit(request, id):
    batch = get_object_or_404(Batch, id=id)
    form = BatchForm(instance=batch)
    if request.method == 'POST':
        form = BatchForm(request.POST, instance=batch)
        if form.is_valid():
            form.save()
            messages.success(request, "Batch updated successfully!")
            return redirect('admin_batch_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Edit Batch", 'back_url_name': "admin_batch_list"})

@admin_required
def admin_batch_delete(request, id):
    batch = get_object_or_404(Batch, id=id)
    batch_name = batch.name
    batch.delete()
    messages.success(request, f"Batch '{batch_name}' deleted successfully.")
    return redirect('admin_batch_list')


# --- Master Data: Courses ---

@admin_required
def admin_course_list(request):
    courses = Course.objects.select_related('department').all().order_by('code')
    return render(request, 'settings/master_list.html', {
        'items': courses,
        'title': "Courses",
        'model_name': "course",
        'create_url_name': "admin_course_create"
    })

@admin_required
def admin_course_create(request):
    form = CourseForm()
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Course created successfully!")
            return redirect('admin_course_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Add Course", 'back_url_name': "admin_course_list"})

@admin_required
def admin_course_edit(request, id):
    course = get_object_or_404(Course, id=id)
    form = CourseForm(instance=course)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, "Course updated successfully!")
            return redirect('admin_course_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Edit Course", 'back_url_name': "admin_course_list"})

@admin_required
def admin_course_delete(request, id):
    course = get_object_or_404(Course, id=id)
    course_code = course.code
    course.delete()
    messages.success(request, f"Course '{course_code}' deleted successfully.")
    return redirect('admin_course_list')


# --- Master Data: Companies ---

@admin_required
def admin_company_list(request):
    companies = Company.objects.all().order_by('name')
    return render(request, 'settings/master_list.html', {
        'items': companies,
        'title': "Companies",
        'model_name': "company",
        'create_url_name': "admin_company_create"
    })

@admin_required
def admin_company_create(request):
    form = CompanyForm()
    if request.method == 'POST':
        form = CompanyForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Company created successfully!")
            return redirect('admin_company_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Add Company", 'back_url_name': "admin_company_list"})

@admin_required
def admin_company_edit(request, id):
    company = get_object_or_404(Company, id=id)
    form = CompanyForm(instance=company)
    if request.method == 'POST':
        form = CompanyForm(request.POST, instance=company)
        if form.is_valid():
            form.save()
            messages.success(request, "Company updated successfully!")
            return redirect('admin_company_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Edit Company", 'back_url_name': "admin_company_list"})

@admin_required
def admin_company_delete(request, id):
    company = get_object_or_404(Company, id=id)
    company_name = company.name
    company.delete()
    messages.success(request, f"Company '{company_name}' deleted successfully.")
    return redirect('admin_company_list')


# --- Master Data: Job Categories ---

@admin_required
def admin_job_category_list(request):
    cats = JobCategory.objects.all().order_by('name')
    return render(request, 'settings/master_list.html', {
        'items': cats,
        'title': "Job Categories",
        'model_name': "job_category",
        'create_url_name': "admin_job_category_create"
    })

@admin_required
def admin_job_category_create(request):
    form = JobCategoryForm()
    if request.method == 'POST':
        form = JobCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Job Category created successfully!")
            return redirect('admin_job_category_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Add Job Category", 'back_url_name': "admin_job_category_list"})

@admin_required
def admin_job_category_edit(request, id):
    cat = get_object_or_404(JobCategory, id=id)
    form = JobCategoryForm(instance=cat)
    if request.method == 'POST':
        form = JobCategoryForm(request.POST, instance=cat)
        if form.is_valid():
            form.save()
            messages.success(request, "Job Category updated successfully!")
            return redirect('admin_job_category_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Edit Job Category", 'back_url_name': "admin_job_category_list"})

@admin_required
def admin_job_category_delete(request, id):
    cat = get_object_or_404(JobCategory, id=id)
    cat_name = cat.name
    cat.delete()
    messages.success(request, f"Job Category '{cat_name}' deleted successfully.")
    return redirect('admin_job_category_list')


# --- Master Data: Event Categories ---

@admin_required
def admin_event_category_list(request):
    cats = EventCategory.objects.all().order_by('name')
    return render(request, 'settings/master_list.html', {
        'items': cats,
        'title': "Event Categories",
        'model_name': "event_category",
        'create_url_name': "admin_event_category_create"
    })

@admin_required
def admin_event_category_create(request):
    form = EventCategoryForm()
    if request.method == 'POST':
        form = EventCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Event Category created successfully!")
            return redirect('admin_event_category_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Add Event Category", 'back_url_name': "admin_event_category_list"})

@admin_required
def admin_event_category_edit(request, id):
    cat = get_object_or_404(EventCategory, id=id)
    form = EventCategoryForm(instance=cat)
    if request.method == 'POST':
        form = EventCategoryForm(request.POST, instance=cat)
        if form.is_valid():
            form.save()
            messages.success(request, "Event Category updated successfully!")
            return redirect('admin_event_category_list')
    return render(request, 'settings/master_form.html', {'form': form, 'title': "Edit Event Category", 'back_url_name': "admin_event_category_list"})

@admin_required
def admin_event_category_delete(request, id):
    cat = get_object_or_404(EventCategory, id=id)
    cat_name = cat.name
    cat.delete()
    messages.success(request, f"Event Category '{cat_name}' deleted successfully.")
    return redirect('admin_event_category_list')
