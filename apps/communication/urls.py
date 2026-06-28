from django.urls import path
from . import views

urlpatterns = [
    path('communication/student/', views.student_requests_list, name='student_requests_list'),
    path('communication/student/send/<int:alumni_id>/', views.student_send_request, name='student_send_request'),
    path('communication/student/cancel/<int:request_id>/', views.student_cancel_request, name='student_cancel_request'),
    path('communication/alumni/', views.alumni_requests_list, name='alumni_requests_list'),
    path('communication/alumni/status/<int:request_id>/<str:new_status>/', views.alumni_update_request_status, name='alumni_update_request_status'),
    path('communication/admin/', views.admin_requests_list, name='admin_requests_list'),
    path('communication/admin/delete/<int:request_id>/', views.admin_delete_request, name='admin_delete_request'),
    path('communication/detail/<int:request_id>/', views.request_detail, name='request_detail'),
]
