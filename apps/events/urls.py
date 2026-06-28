from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/admin/events/', views.admin_events_list, name='admin_events_list'),
    path('dashboard/admin/events/delete/<int:event_id>/', views.admin_event_delete, name='admin_event_delete'),
    
    path('events/upcoming/', views.event_upcoming_list, name='event_upcoming_list'),
    path('events/detail/<int:event_id>/', views.event_details_view, name='event_details_view'),
    path('events/register/<int:event_id>/', views.event_register_view, name='event_register_view'),
    path('events/cancel/<int:registration_id>/', views.event_cancel_registration_view, name='event_cancel_registration_view'),
    path('events/my-registrations/', views.event_my_registrations, name='event_my_registrations'),
    path('events/admin/participants/', views.admin_event_participants, name='admin_event_participants'),
    path('events/admin/participants/attendance/<int:registration_id>/', views.admin_mark_attendance, name='admin_mark_attendance'),
    path('events/admin/participants/delete/<int:registration_id>/', views.admin_delete_registration, name='admin_delete_registration'),
    path('events/admin/participants/export/', views.admin_export_participants, name='admin_export_participants'),
]
