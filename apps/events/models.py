from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    venue = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_events')

    class Meta:
        db_table = 'core_event'

    def __str__(self):
        return self.title

class EventRegistration(models.Model):
    STATUS_CHOICES = [
        ('REGISTERED', 'Registered'),
        ('ATTENDED', 'Attended'),
        ('ABSENT', 'Absent'),
        ('CANCELLED', 'Cancelled'),
    ]
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='event_registrations')
    registration_date = models.DateTimeField(auto_now_add=True)
    attendance_status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='REGISTERED')
    check_in_time = models.DateTimeField(null=True, blank=True)
    remarks = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'core_eventregistration'
        constraints = [
            models.UniqueConstraint(fields=['event', 'user'], name='unique_event_user_registration')
        ]

    def __str__(self):
        return f"{self.user.username} registered for {self.event.title} [{self.attendance_status}]"
