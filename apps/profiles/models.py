from django.db import models
from django.contrib.auth.models import User

class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    usn = models.CharField(max_length=15, unique=True)
    department = models.CharField(max_length=50)
    batch = models.CharField(max_length=10)  # e.g., "2020-2024" or "2022"
    phone = models.CharField(max_length=15)
    profile_picture = models.ImageField(upload_to='profile_pics/students/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'authentication_studentprofile'

    def __str__(self):
        return f"{self.user.username} - Student ({self.usn})"

class AlumniProfile(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='alumni_profile')
    graduation_year = models.IntegerField()
    company = models.CharField(max_length=100, blank=True, null=True)
    designation = models.CharField(max_length=100, blank=True, null=True)
    department = models.CharField(max_length=50, blank=True, null=True)
    phone = models.CharField(max_length=15)
    profile_picture = models.ImageField(upload_to='profile_pics/alumni/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    achievements = models.TextField(blank=True, null=True)
    approval_status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')

    class Meta:
        db_table = 'authentication_alumniprofile'

    def __str__(self):
        return f"{self.user.username} - Alumni ({self.graduation_year}) [{self.approval_status}]"
