from django.db import models

class Department(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = 'core_department'

    def __str__(self):
        return f"{self.name} ({self.code})"


class Batch(models.Model):
    name = models.CharField(max_length=20, unique=True)

    class Meta:
        db_table = 'core_batch'

    def __str__(self):
        return self.name


class Course(models.Model):
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')

    class Meta:
        db_table = 'core_course'

    def __str__(self):
        return f"{self.name} ({self.code})"


class Company(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'core_company'

    def __str__(self):
        return self.name


class JobCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'core_jobcategory'

    def __str__(self):
        return self.name


class EventCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        db_table = 'core_eventcategory'

    def __str__(self):
        return self.name


class SystemSetting(models.Model):
    # College Settings
    college_name = models.CharField(max_length=200, default="MIT Campus")
    college_logo = models.ImageField(upload_to='settings/logos/', blank=True, null=True)
    college_address = models.TextField(blank=True, null=True)
    contact_number = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    facebook_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    academic_year = models.CharField(max_length=20, default="2025-2026")

    # System Settings
    default_profile_image = models.ImageField(upload_to='settings/defaults/', blank=True, null=True)
    max_upload_size = models.IntegerField(default=5, help_text="Maximum upload size in MB")
    allowed_file_types = models.CharField(max_length=200, default="pdf,doc,docx,png,jpg,jpeg")
    pagination_size = models.IntegerField(default=10)
    date_format = models.CharField(max_length=50, default="Y-m-d")
    time_zone = models.CharField(max_length=100, default="Asia/Kolkata")
    maintenance_mode = models.BooleanField(default=False)

    class Meta:
        db_table = 'core_systemsetting'

    @classmethod
    def get_settings(cls):
        settings, created = cls.objects.get_or_create(id=1)
        return settings

    def __str__(self):
        return "Global System Settings"
