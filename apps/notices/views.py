from django.shortcuts import render, redirect, get_object_or_404, reverse
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Q, Exists, OuterRef
from django.utils import timezone

from apps.common.decorators import admin_required
from .models import Notice, NoticeRead
from .forms import NoticeForm

@admin_required
def admin_notices_list(request):
    """Displays active notifications, handles notice creation, and shows notice statistics."""
    notices = Notice.objects.all().order_by('-created_at')
    form = NoticeForm()
    
    if request.method == 'POST':
        form = NoticeForm(request.POST)
        if form.is_valid():
            notice = form.save(commit=False)
            notice.created_by = request.user
            notice.save()
            messages.success(request, f"Successfully posted notice: '{notice.title}'!")
            return redirect('admin_notices_list')

    # Compute statistics
    total_notices = Notice.objects.count()
    active_notices = Notice.objects.filter(is_archived=False).count()
    archived_notices = Notice.objects.filter(is_archived=True).count()

    # Pre-calculate user counts for dynamic unread calculation
    student_count = User.objects.filter(student_profile__isnull=False).count()
    alumni_count = User.objects.filter(alumni_profile__approval_status='APPROVED').count()

    for notice in notices:
        if notice.target_audience == 'STUDENT':
            eligible = student_count
        elif notice.target_audience == 'ALUMNI':
            eligible = alumni_count
        else:
            eligible = student_count + alumni_count

        notice.read_count = notice.reads.filter(is_read=True).count()
        notice.unread_count = max(0, eligible - notice.read_count)
            
    context = {
        'notices': notices,
        'form': form,
        'total_notices': total_notices,
        'active_notices': active_notices,
        'archived_notices': archived_notices,
    }
    return render(request, 'admin/notices_manage.html', context)


@admin_required
def admin_notice_delete(request, notice_id):
    """Handles notice deletion."""
    if request.method == 'POST':
        notice = get_object_or_404(Notice, id=notice_id)
        title = notice.title
        notice.delete()
        messages.success(request, f"Successfully deleted notice: '{title}'.")
    return redirect('admin_notices_list')


@admin_required
def admin_notice_edit(request, notice_id):
    """Handles notice editing by Administrator."""
    notice = get_object_or_404(Notice, id=notice_id)
    
    if request.method == 'POST':
        form = NoticeForm(request.POST, instance=notice)
        if form.is_valid():
            form.save()
            messages.success(request, f"Successfully updated notice: '{notice.title}'.")
            return redirect('admin_notices_list')
    else:
        form = NoticeForm(instance=notice)
        
    context = {
        'form': form,
        'notice': notice,
    }
    return render(request, 'admin/notice_edit.html', context)


@admin_required
def admin_notice_archive(request, notice_id):
    """Toggles the archived status of a notice."""
    if request.method == 'POST':
        notice = get_object_or_404(Notice, id=notice_id)
        notice.is_archived = not notice.is_archived
        notice.save()
        status = "archived" if notice.is_archived else "unarchived"
        messages.success(request, f"Successfully {status} notice: '{notice.title}'.")
    return redirect('admin_notices_list')


@login_required
def notices_list(request):
    """Renders search/filterable list of active notices matching role permissions."""
    if request.user.is_superuser or request.user.is_staff:
        return redirect('admin_notices_list')
        
    if hasattr(request.user, 'student_profile'):
        audience = ['ALL', 'STUDENT']
    elif hasattr(request.user, 'alumni_profile'):
        if request.user.alumni_profile.approval_status != 'APPROVED':
            messages.error(request, "Your alumni account registration is pending admin approval.")
            return redirect('login')
        audience = ['ALL', 'ALUMNI']
    else:
        messages.error(request, "Access denied.")
        return redirect('landing')

    notices = Notice.objects.filter(target_audience__in=audience, is_archived=False).order_by('-created_at')

    # Category Filter
    category = request.GET.get('category', '').strip()
    if category:
        notices = notices.filter(category=category)

    # Search Query
    q = request.GET.get('q', '').strip()
    if q:
        notices = notices.filter(Q(title__icontains=q) | Q(content__icontains=q))

    # Annotate read status for each notice using Exists query
    reads = NoticeRead.objects.filter(notice=OuterRef('pk'), user=request.user, is_read=True)
    notices = notices.annotate(is_read=Exists(reads))

    # Pagination (10 per page)
    paginator = Paginator(notices, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'category': category,
        'q': q,
        'categories': Notice.CATEGORY_CHOICES,
    }
    return render(request, 'notices/notices_list.html', context)


@login_required
def notice_detail(request, notice_id):
    """Renders details of a single notice, automatically marking it as read."""
    notice = get_object_or_404(Notice, id=notice_id)
    
    # Permission verification
    if not (request.user.is_superuser or request.user.is_staff):
        if hasattr(request.user, 'student_profile'):
            allowed_audience = ['ALL', 'STUDENT']
        elif hasattr(request.user, 'alumni_profile'):
            if request.user.alumni_profile.approval_status != 'APPROVED':
                messages.error(request, "Access denied.")
                return redirect('login')
            allowed_audience = ['ALL', 'ALUMNI']
        else:
            messages.error(request, "Access denied.")
            return redirect('landing')
            
        if notice.target_audience not in allowed_audience or notice.is_archived:
            messages.error(request, "You do not have permission to view this notice.")
            return redirect('notices_list')

    # Automatically mark as read
    NoticeRead.objects.get_or_create(notice=notice, user=request.user, defaults={'is_read': True})
    
    context = {
        'notice': notice,
    }
    return render(request, 'notices/notice_detail.html', context)


@login_required
def notice_mark_read(request, notice_id):
    """Explicitly marks a notice as read and redirects back."""
    notice = get_object_or_404(Notice, id=notice_id)
    
    # Permission verification
    if not (request.user.is_superuser or request.user.is_staff):
        if hasattr(request.user, 'student_profile'):
            allowed_audience = ['ALL', 'STUDENT']
        elif hasattr(request.user, 'alumni_profile'):
            if request.user.alumni_profile.approval_status != 'APPROVED':
                return redirect('login')
            allowed_audience = ['ALL', 'ALUMNI']
        else:
            return redirect('landing')
            
        if notice.target_audience not in allowed_audience or notice.is_archived:
            messages.error(request, "Access denied.")
            return redirect('notices_list')
            
    NoticeRead.objects.get_or_create(notice=notice, user=request.user, defaults={'is_read': True})
    
    next_url = request.GET.get('next') or request.META.get('HTTP_REFERER') or reverse('notices_list')
    return redirect(next_url)
