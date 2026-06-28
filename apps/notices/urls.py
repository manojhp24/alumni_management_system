from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/admin/notices/', views.admin_notices_list, name='admin_notices_list'),
    path('dashboard/admin/notices/delete/<int:notice_id>/', views.admin_notice_delete, name='admin_notice_delete'),
    path('dashboard/admin/notices/edit/<int:notice_id>/', views.admin_notice_edit, name='admin_notice_edit'),
    path('dashboard/admin/notices/archive/<int:notice_id>/', views.admin_notice_archive, name='admin_notice_archive'),
    path('notices/', views.notices_list, name='notices_list'),
    path('notices/detail/<int:notice_id>/', views.notice_detail, name='notice_detail'),
    path('notices/mark-read/<int:notice_id>/', views.notice_mark_read, name='notice_mark_read'),
]
