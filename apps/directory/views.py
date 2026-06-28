import re
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db import models

from apps.common.decorators import admin_required
from apps.profiles.models import AlumniProfile
from apps.profiles.forms import AdminAlumniProfileEditForm

def parse_batch_to_year(batch_str):
    # Matches a 4-digit number like 2024 or 2020-2024 (extracts 2024)
    matches = re.findall(r'\b\d{4}\b', batch_str)
    if matches:
        return int(matches[-1])
    return None

@login_required
def alumni_directory(request):
    is_admin = request.user.is_superuser or request.user.is_staff
    is_student = hasattr(request.user, 'student_profile')
    is_alumni = hasattr(request.user, 'alumni_profile')

    if not (is_admin or is_student or is_alumni):
        messages.error(request, "Access denied. You do not have permission to view the Directory.")
        return redirect('landing')

    # Base queryset depending on role
    if is_admin:
        queryset = AlumniProfile.objects.all().select_related('user').order_by('user__username')
    else:
        queryset = AlumniProfile.objects.filter(approval_status='APPROVED').select_related('user').order_by('user__username')

    # Unique list of departments and graduation years for filter options
    departments = AlumniProfile.objects.exclude(department=None).exclude(department='').values_list('department', flat=True).distinct().order_by('department')
    graduation_years = AlumniProfile.objects.values_list('graduation_year', flat=True).distinct().order_by('-graduation_year')

    # Get search parameters
    q_name = request.GET.get('name', '').strip()
    q_dept = request.GET.get('department', '').strip()
    q_year = request.GET.get('graduation_year', '').strip()
    q_company = request.GET.get('company', '').strip()
    q_designation = request.GET.get('designation', '').strip()
    q_batch = request.GET.get('batch', '').strip()
    q_status = request.GET.get('approval_status', '').strip()

    # Apply Q filters
    if q_name:
        queryset = queryset.filter(
            models.Q(user__username__icontains=q_name) |
            models.Q(user__first_name__icontains=q_name) |
            models.Q(user__last_name__icontains=q_name)
        )

    if q_dept:
        queryset = queryset.filter(department=q_dept)

    if q_year:
        try:
            queryset = queryset.filter(graduation_year=int(q_year))
        except ValueError:
            pass

    if q_company:
        queryset = queryset.filter(company__icontains=q_company)

    if q_designation:
        queryset = queryset.filter(designation__icontains=q_designation)

    if q_batch:
        parsed_year = parse_batch_to_year(q_batch)
        if parsed_year:
            queryset = queryset.filter(graduation_year=parsed_year)
        else:
            try:
                queryset = queryset.filter(graduation_year=int(q_batch))
            except ValueError:
                queryset = queryset.none()

    if is_admin and q_status:
        queryset = queryset.filter(approval_status=q_status)

    # Paginate results (12 per page)
    paginator = Paginator(queryset, 12)
    page_number = request.GET.get('page')
    try:
        page_obj = paginator.page(page_number)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    # Build clear query string for pagination links
    query_params = request.GET.copy()
    if 'page' in query_params:
        query_params.pop('page')
    query_string = query_params.urlencode()

    context = {
        'page_obj': page_obj,
        'departments': departments,
        'graduation_years': graduation_years,
        'q_name': q_name,
        'q_dept': q_dept,
        'q_year': q_year,
        'q_company': q_company,
        'q_designation': q_designation,
        'q_batch': q_batch,
        'q_status': q_status,
        'query_string': query_string,
    }
    return render(request, 'directory/directory.html', context)


@login_required
def alumni_profile_detail(request, profile_id):
    is_admin = request.user.is_superuser or request.user.is_staff
    is_student = hasattr(request.user, 'student_profile')
    is_alumni = hasattr(request.user, 'alumni_profile')

    if not (is_admin or is_student or is_alumni):
        messages.error(request, "Access denied. You do not have permission to view this profile.")
        return redirect('landing')

    try:
        profile = AlumniProfile.objects.select_related('user').get(id=profile_id)
    except AlumniProfile.DoesNotExist:
        messages.error(request, "Alumni profile not found.")
        return redirect('alumni_directory')

    # Students and Alumni can only view APPROVED profiles
    if not is_admin and profile.approval_status != 'APPROVED':
        messages.error(request, "Access denied. This profile is not available to view.")
        return redirect('alumni_directory')

    is_own_profile = (request.user == profile.user)

    context = {
        'profile': profile,
        'is_own_profile': is_own_profile,
    }
    return render(request, 'directory/profile_detail.html', context)


@admin_required
def admin_alumni_profile_edit(request, profile_id):
    try:
        profile = AlumniProfile.objects.select_related('user').get(id=profile_id)
    except AlumniProfile.DoesNotExist:
        messages.error(request, "Alumni profile not found.")
        return redirect('alumni_directory')

    form = AdminAlumniProfileEditForm(instance=profile)
    if request.method == 'POST':
        form = AdminAlumniProfileEditForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, f"Alumni profile for {profile.user.username} updated successfully!")
            return redirect('alumni_profile_detail', profile_id=profile.id)
        else:
            messages.error(request, "Please correct the errors below.")

    context = {
        'profile': profile,
        'form': form,
    }
    return render(request, 'directory/profile_edit.html', context)


@admin_required
def admin_alumni_profile_delete(request, profile_id):
    if request.method == 'POST':
        try:
            profile = AlumniProfile.objects.get(id=profile_id)
            user = profile.user
            username = user.username
            user.delete() # cascades to delete profile
            messages.success(request, f"Deleted alumni account for {username} successfully.")
        except AlumniProfile.DoesNotExist:
            messages.error(request, "Alumni profile not found.")
    return redirect('alumni_directory')
