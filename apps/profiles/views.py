from django.shortcuts import render, redirect
from django.contrib import messages
from apps.common.decorators import student_required, alumni_required, admin_required
from .models import StudentProfile, AlumniProfile
from .forms import StudentProfileForm, AlumniProfileForm

@student_required
def student_my_profile(request):
    """View and edit current student's profile."""
    try:
        profile = request.user.student_profile
    except StudentProfile.DoesNotExist:
        messages.error(request, "Student profile not found.")
        return redirect('student_dashboard')

    form = StudentProfileForm(instance=profile)
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated successfully!")
            return redirect('student_my_profile')
        else:
            messages.error(request, "Please correct the errors below.")
            
    return render(request, 'profiles/student_profile.html', {'profile': profile, 'form': form})

@alumni_required
def alumni_my_profile(request):
    """View and edit current alumni's profile."""
    try:
        profile = request.user.alumni_profile
    except AlumniProfile.DoesNotExist:
        messages.error(request, "Alumni profile not found.")
        return redirect('alumni_dashboard')

    form = AlumniProfileForm(instance=profile)
    if request.method == 'POST':
        form = AlumniProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated successfully!")
            return redirect('alumni_my_profile')
        else:
            messages.error(request, "Please correct the errors below.")
            
    return render(request, 'profiles/alumni_profile.html', {'profile': profile, 'form': form})

@admin_required
def admin_student_profile_view(request, profile_id):
    """Read-only view for administrator to inspect a student's profile details."""
    try:
        profile = StudentProfile.objects.select_related('user').get(id=profile_id)
    except StudentProfile.DoesNotExist:
        messages.error(request, "Student profile not found.")
        return redirect('admin_students_list')
    return render(request, 'profiles/admin_student_view.html', {'profile': profile})

@admin_required
def admin_alumni_profile_view(request, profile_id):
    """Read-only view for administrator to inspect an alumni's profile details."""
    try:
        profile = AlumniProfile.objects.select_related('user').get(id=profile_id)
    except AlumniProfile.DoesNotExist:
        messages.error(request, "Alumni profile not found.")
        return redirect('admin_alumni_list')
    return render(request, 'profiles/admin_alumni_view.html', {'profile': profile})
