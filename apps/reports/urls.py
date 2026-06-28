from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/admin/reports/', views.admin_reports_view, name='admin_reports'),
]
