from django.db import models
from apps.profiles.models import StudentProfile, AlumniProfile

class CommunicationRequest(models.Model):
    TYPE_CHOICES = [
        ('MENTORSHIP', 'Mentorship'),
        ('CAREER', 'Career Guidance'),
        ('INTERNSHIP', 'Internship'),
        ('NETWORKING', 'Networking'),
        ('GENERAL', 'General'),
    ]
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('ACCEPTED', 'Accepted'),
        ('REJECTED', 'Rejected'),
        ('COMPLETED', 'Completed'),
    ]
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='sent_requests')
    alumni = models.ForeignKey(AlumniProfile, on_delete=models.CASCADE, related_name='incoming_requests')
    subject = models.CharField(max_length=150)
    message = models.TextField()
    request_type = models.CharField(max_length=15, choices=TYPE_CHOICES, default='GENERAL')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'core_communicationrequest'

    def __str__(self):
        return f"Request from {self.student.user.username} to {self.alumni.user.username} [{self.status}]"
