from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/student/profile/', views.student_my_profile, name='student_my_profile'),
    path('dashboard/alumni/profile/', views.alumni_my_profile, name='alumni_my_profile'),
    path('profile/student/<int:profile_id>/', views.admin_student_profile_view, name='admin_student_profile_view'),
    path('profile/alumni/<int:profile_id>/', views.admin_alumni_profile_view, name='admin_alumni_profile_view'),
]
