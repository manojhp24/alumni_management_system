from django.urls import path
from . import views

urlpatterns = [
    path('placement/jobs/', views.job_list, name='job_list'),
    path('placement/jobs/<int:job_id>/', views.job_detail, name='job_detail'),
    path('placement/jobs/<int:job_id>/apply/', views.job_apply, name='job_apply'),
    path('placement/applications/', views.student_applications, name='student_applications'),
    path('placement/applications/withdraw/<int:application_id>/', views.job_withdraw, name='job_withdraw'),
    path('placement/alumni/jobs/', views.alumni_jobs_list, name='alumni_jobs_list'),
    path('placement/alumni/jobs/create/', views.job_create, name='job_create'),
    path('placement/alumni/jobs/<int:job_id>/edit/', views.job_edit, name='job_edit'),
    path('placement/alumni/jobs/<int:job_id>/delete/', views.job_delete, name='job_delete'),
    path('placement/alumni/jobs/<int:job_id>/applications/', views.alumni_applications_list, name='alumni_applications_list'),
    path('placement/alumni/applications/status/<int:application_id>/<str:new_status>/', views.alumni_application_update_status, name='alumni_application_update_status'),
    path('placement/alumni/jobs/<int:job_id>/close/', views.alumni_close_job, name='alumni_close_job'),
    path('placement/admin/jobs/', views.admin_jobs_list, name='admin_jobs_list'),
    path('placement/admin/jobs/<int:job_id>/delete/', views.admin_job_delete, name='admin_job_delete'),
    path('placement/admin/applications/', views.admin_applications_list, name='admin_applications_list'),
]
