from django.urls import path
from . import views

urlpatterns = [
    path('directory/', views.alumni_directory, name='alumni_directory'),
    path('directory/profile/<int:profile_id>/', views.alumni_profile_detail, name='alumni_profile_detail'),
    path('directory/profile/<int:profile_id>/edit/', views.admin_alumni_profile_edit, name='admin_alumni_profile_edit'),
    path('directory/profile/<int:profile_id>/delete/', views.admin_alumni_profile_delete, name='admin_alumni_profile_delete'),
]
