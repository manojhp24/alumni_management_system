from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/student/', views.student_dashboard, name='student_dashboard'),
    path('dashboard/alumni/', views.alumni_dashboard, name='alumni_dashboard'),
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/admin/students/', views.admin_students_list, name='admin_students_list'),
    path('dashboard/admin/alumni/', views.admin_alumni_list, name='admin_alumni_list'),
]
