from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/admin/feedback/', views.admin_feedback_list, name='admin_feedback_list'),
    path('dashboard/admin/feedback/detail/<int:feedback_id>/', views.admin_feedback_detail, name='admin_feedback_detail'),
    path('dashboard/admin/feedback/delete/<int:feedback_id>/', views.admin_feedback_delete, name='admin_feedback_delete'),
    
    path('feedback/', views.student_alumni_feedback_list, name='feedback_list'),
    path('feedback/submit/', views.feedback_submit, name='feedback_submit'),
    path('feedback/edit/<int:feedback_id>/', views.feedback_edit, name='feedback_edit'),
    path('feedback/delete/<int:feedback_id>/', views.feedback_delete, name='feedback_delete'),
    path('feedback/detail/<int:feedback_id>/', views.feedback_detail, name='feedback_detail'),
]
