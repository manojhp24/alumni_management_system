from django.db import models
from django.contrib.auth.models import User

class Notice(models.Model):
    AUDIENCE_CHOICES = [
        ('ALL', 'All'),
        ('STUDENT', 'Students Only'),
        ('ALUMNI', 'Alumni Only'),
    ]
    CATEGORY_CHOICES = [
        ('GENERAL', 'General Announcement'),
        ('ACADEMIC', 'Academic/Exams'),
        ('EVENT', 'Events & Activities'),
        ('PLACEMENT', 'Placements & Career'),
        ('OTHER', 'Others'),
    ]
    title = models.CharField(max_length=150)
    content = models.TextField()
    target_audience = models.CharField(max_length=10, choices=AUDIENCE_CHOICES, default='ALL')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='GENERAL')
    is_archived = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_notices')

    class Meta:
        db_table = 'core_notice'

    def __str__(self):
        return self.title

class NoticeRead(models.Model):
    notice = models.ForeignKey(Notice, on_delete=models.CASCADE, related_name='reads')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notice_reads')
    is_read = models.BooleanField(default=True)
    read_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'core_noticeread'
        constraints = [
            models.UniqueConstraint(fields=['notice', 'user'], name='unique_notice_user_read')
        ]

    def __str__(self):
        return f"{self.user.username} read {self.notice.title}"
