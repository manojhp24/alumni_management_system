from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import models

from apps.common.decorators import admin_required
from .models import Feedback
from .forms import FeedbackForm, AdminFeedbackForm

@admin_required
def admin_feedback_list(request):
    """Lists and filters feedbacks sent by students/alumni with search and pagination."""
    feedbacks = Feedback.objects.all().select_related('user').order_by('-created_at')

    # Counters
    total_count = Feedback.objects.count()
    pending_count = Feedback.objects.filter(status='PENDING').count()
    reviewed_count = Feedback.objects.filter(status='REVIEWED').count()
    resolved_count = Feedback.objects.filter(status='RESOLVED').count()

    # Filters
    category = request.GET.get('category', '').strip()
    if category:
        feedbacks = feedbacks.filter(category=category)

    status = request.GET.get('status', '').strip()
    if status:
        feedbacks = feedbacks.filter(status=status)

    # Search
    q = request.GET.get('q', '').strip()
    if q:
        feedbacks = feedbacks.filter(models.Q(subject__icontains=q) | models.Q(message__icontains=q) | models.Q(user__username__icontains=q))

    # Pagination
    paginator = Paginator(feedbacks, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'category': category,
        'status': status,
        'q': q,
        'categories': Feedback.CATEGORY_CHOICES,
        'statuses': Feedback.STATUS_CHOICES,
        'total_count': total_count,
        'pending_count': pending_count,
        'reviewed_count': reviewed_count,
        'resolved_count': resolved_count,
    }
    return render(request, 'admin/feedback_list.html', context)


@admin_required
def admin_feedback_detail(request, feedback_id):
    """Allows Admin to view feedback details and update status/remarks."""
    feedback = get_object_or_404(Feedback, id=feedback_id)
    
    if request.method == 'POST':
        form = AdminFeedbackForm(request.POST, instance=feedback)
        if form.is_valid():
            form.save()
            messages.success(request, f"Successfully updated feedback status to '{feedback.get_status_display()}'.")
            return redirect('admin_feedback_list')
    else:
        form = AdminFeedbackForm(instance=feedback)
        
    context = {
        'feedback': feedback,
        'form': form,
    }
    return render(request, 'admin/feedback_detail.html', context)


@admin_required
def admin_feedback_delete(request, feedback_id):
    """Allows Admin to delete any feedback."""
    if request.method == 'POST':
        feedback = get_object_or_404(Feedback, id=feedback_id)
        feedback.delete()
        messages.success(request, "Feedback deleted successfully.")
    return redirect('admin_feedback_list')


@login_required
def student_alumni_feedback_list(request):
    """Lists feedback submitted by the logged-in student or alumnus."""
    if request.user.is_superuser or request.user.is_staff:
        return redirect('admin_feedback_list')
        
    # Check if approved alumnus
    if hasattr(request.user, 'alumni_profile') and request.user.alumni_profile.approval_status != 'APPROVED':
        messages.error(request, "Your alumni account registration is pending admin approval.")
        return redirect('login')
        
    feedbacks = Feedback.objects.filter(user=request.user).order_by('-created_at')
    
    # Pagination
    paginator = Paginator(feedbacks, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
    }
    return render(request, 'feedback/feedback_list.html', context)


@login_required
def feedback_submit(request):
    """Handles feedback submission for students and alumni."""
    if request.user.is_superuser or request.user.is_staff:
        return redirect('admin_feedback_list')
        
    # Check role & approval
    if hasattr(request.user, 'student_profile'):
        role = 'student'
    elif hasattr(request.user, 'alumni_profile'):
        if request.user.alumni_profile.approval_status != 'APPROVED':
            messages.error(request, "Your alumni account registration is pending admin approval.")
            return redirect('login')
        role = 'alumni'
    else:
        messages.error(request, "Access denied.")
        return redirect('landing')

    if request.method == 'POST':
        form = FeedbackForm(request.POST, role=role)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            messages.success(request, "Feedback submitted successfully. Thank you for your response!")
            return redirect('feedback_list')
    else:
        form = FeedbackForm(role=role)
        
    context = {
        'form': form,
    }
    return render(request, 'feedback/feedback_submit.html', context)


@login_required
def feedback_edit(request, feedback_id):
    """Allows editing pending feedback."""
    feedback = get_object_or_404(Feedback, id=feedback_id, user=request.user)
    
    # Validation: Only pending can be edited
    if feedback.status != 'PENDING':
        messages.error(request, "Reviewed or resolved feedback cannot be edited.")
        return redirect('feedback_list')
        
    role = 'student' if hasattr(request.user, 'student_profile') else 'alumni'
    
    if request.method == 'POST':
        form = FeedbackForm(request.POST, instance=feedback, role=role)
        if form.is_valid():
            form.save()
            messages.success(request, "Feedback updated successfully.")
            return redirect('feedback_list')
    else:
        form = FeedbackForm(instance=feedback, role=role)
        
    context = {
        'form': form,
        'feedback': feedback,
    }
    return render(request, 'feedback/feedback_submit.html', context)


@login_required
def feedback_delete(request, feedback_id):
    """Allows deleting pending feedback."""
    if request.method == 'POST':
        feedback = get_object_or_404(Feedback, id=feedback_id, user=request.user)
        
        # Validation: Only pending can be deleted
        if feedback.status != 'PENDING':
            messages.error(request, "Reviewed or resolved feedback cannot be deleted.")
        else:
            feedback.delete()
            messages.success(request, "Feedback deleted successfully.")
            
    return redirect('feedback_list')


@login_required
def feedback_detail(request, feedback_id):
    """Shows detailed feedback and admin remarks."""
    feedback = get_object_or_404(Feedback, id=feedback_id, user=request.user)
    
    context = {
        'feedback': feedback,
    }
    return render(request, 'feedback/feedback_detail.html', context)
