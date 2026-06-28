from django.db import models
from django.contrib.auth.models import User

class Feedback(models.Model):
    CATEGORY_CHOICES = [
        ('GENERAL', 'General'),
        ('EVENT', 'Event'),
        ('MENTORSHIP', 'Mentorship'),
        ('PORTAL', 'Alumni Portal'),
        ('PLACEMENT', 'Placement'),
        ('SUGGESTION', 'Suggestion'),
        ('COMPLAINT', 'Complaint'),
    ]
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('REVIEWED', 'Reviewed'),
        ('RESOLVED', 'Resolved'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='feedbacks')
    subject = models.CharField(max_length=150)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='GENERAL')
    message = models.TextField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDING')
    admin_remarks = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'core_feedback'

    def __str__(self):
        return f"Feedback from {self.user.username} - {self.subject} [{self.status}]"
