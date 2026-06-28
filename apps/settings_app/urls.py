from django.urls import path
from . import views

urlpatterns = [
    # System Settings & Configuration (Phase 11)
    path('settings/', views.admin_settings_dashboard, name='admin_settings_dashboard'),
    path('settings/system/', views.admin_settings_update, name='admin_settings_update'),
    path('settings/users/', views.admin_users_list, name='admin_users_list'),
    path('settings/users/active/<int:user_id>/', views.admin_user_toggle_active, name='admin_user_toggle_active'),
    path('settings/users/reset/<int:user_id>/', views.admin_user_reset_password, name='admin_user_reset_password'),
    
    # Departments CRUD
    path('settings/master/departments/', views.admin_department_list, name='admin_department_list'),
    path('settings/master/departments/create/', views.admin_department_create, name='admin_department_create'),
    path('settings/master/departments/edit/<int:id>/', views.admin_department_edit, name='admin_department_edit'),
    path('settings/master/departments/delete/<int:id>/', views.admin_department_delete, name='admin_department_delete'),
    path('settings/master/departments/toggle/<int:id>/', views.admin_department_toggle, name='admin_department_toggle'),

    # Batches CRUD
    path('settings/master/batches/', views.admin_batch_list, name='admin_batch_list'),
    path('settings/master/batches/create/', views.admin_batch_create, name='admin_batch_create'),
    path('settings/master/batches/edit/<int:id>/', views.admin_batch_edit, name='admin_batch_edit'),
    path('settings/master/batches/delete/<int:id>/', views.admin_batch_delete, name='admin_batch_delete'),

    # Courses CRUD
    path('settings/master/courses/', views.admin_course_list, name='admin_course_list'),
    path('settings/master/courses/create/', views.admin_course_create, name='admin_course_create'),
    path('settings/master/courses/edit/<int:id>/', views.admin_course_edit, name='admin_course_edit'),
    path('settings/master/courses/delete/<int:id>/', views.admin_course_delete, name='admin_course_delete'),

    # Companies CRUD
    path('settings/master/companies/', views.admin_company_list, name='admin_company_list'),
    path('settings/master/companies/create/', views.admin_company_create, name='admin_company_create'),
    path('settings/master/companies/edit/<int:id>/', views.admin_company_edit, name='admin_company_edit'),
    path('settings/master/companies/delete/<int:id>/', views.admin_company_delete, name='admin_company_delete'),

    # Job Categories CRUD
    path('settings/master/job-categories/', views.admin_job_category_list, name='admin_job_category_list'),
    path('settings/master/job-categories/create/', views.admin_job_category_create, name='admin_job_category_create'),
    path('settings/master/job-categories/edit/<int:id>/', views.admin_job_category_edit, name='admin_job_category_edit'),
    path('settings/master/job-categories/delete/<int:id>/', views.admin_job_category_delete, name='admin_job_category_delete'),

    # Event Categories CRUD
    path('settings/master/event-categories/', views.admin_event_category_list, name='admin_event_category_list'),
    path('settings/master/event-categories/create/', views.admin_event_category_create, name='admin_event_category_create'),
    path('settings/master/event-categories/edit/<int:id>/', views.admin_event_category_edit, name='admin_event_category_edit'),
    path('settings/master/event-categories/delete/<int:id>/', views.admin_event_category_delete, name='admin_event_category_delete'),
]
