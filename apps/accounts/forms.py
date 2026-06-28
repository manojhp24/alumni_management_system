from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from apps.profiles.models import StudentProfile, AlumniProfile

class StudentRegistrationForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        try:
            from apps.settings_app.models import Department
            depts = Department.objects.filter(is_active=True)
            if depts.exists():
                choices = [('', 'Select Department')] + [(d.code, d.name) for d in depts]
                self.fields['department'].widget.choices = choices
        except Exception:
            pass

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'id': 'reg-username',
            'placeholder': 'username'
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'id': 'reg-email',
            'placeholder': 'name@email.com'
        })
    )
    department = forms.CharField(
        max_length=50,
        widget=forms.Select(
            choices=[
                ('', 'Select Department'),
                ('CSE', 'Computer Science & Engineering'),
                ('ISE', 'Information Science & Engineering'),
                ('ECE', 'Electronics & Communication Engineering'),
                ('ME', 'Mechanical Engineering'),
                ('CV', 'Civil Engineering'),
                ('MCA', 'Master of Computer Applications'),
                ('MBA', 'Master of Business Administration'),
            ],
            attrs={'id': 'reg-branch'}
        )
    )
    usn = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            'id': 'reg-roll-number',
            'placeholder': 'e.g. 4MH20CS001'
        })
    )
    batch = forms.CharField(
        max_length=10,
        widget=forms.TextInput(attrs={
            'id': 'reg-batch',
            'placeholder': 'e.g. 2022-2026'
        })
    )
    student_phone = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            'id': 'reg-student-phone',
            'placeholder': 'e.g. 9876543210'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'id': 'reg-password',
            'placeholder': '••••••••'
        })
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'id': 'reg-confirm-password',
            'placeholder': '••••••••'
        })
    )

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise ValidationError("A user with this username already exists.")
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("A user with this email address already exists.")
        return email

    def clean_usn(self):
        usn = self.cleaned_data.get('usn').strip().upper()
        if StudentProfile.objects.filter(usn=usn).exists():
            raise ValidationError("This USN is already registered.")
        return usn

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")
        return cleaned_data

    def save(self):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password']
        )
        StudentProfile.objects.create(
            user=user,
            usn=self.cleaned_data['usn'].strip().upper(),
            department=self.cleaned_data['department'],
            batch=self.cleaned_data['batch'],
            phone=self.cleaned_data['student_phone']
        )
        return user


class AlumniRegistrationForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        try:
            from apps.settings_app.models import Department
            depts = Department.objects.filter(is_active=True)
            if depts.exists():
                choices = [('', 'Select Department')] + [(d.code, d.name) for d in depts]
                self.fields['department'].widget.choices = choices
        except Exception:
            pass

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'id': 'reg-username',
            'placeholder': 'username'
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'id': 'reg-email',
            'placeholder': 'name@email.com'
        })
    )
    department = forms.CharField(
        max_length=50,
        widget=forms.Select(
            choices=[
                ('', 'Select Department'),
                ('CSE', 'Computer Science & Engineering'),
                ('ISE', 'Information Science & Engineering'),
                ('ECE', 'Electronics & Communication Engineering'),
                ('ME', 'Mechanical Engineering'),
                ('CV', 'Civil Engineering'),
                ('MCA', 'Master of Computer Applications'),
                ('MBA', 'Master of Business Administration'),
            ],
            attrs={'id': 'reg-branch'}
        )
    )
    graduation_year = forms.IntegerField(
        min_value=2000,
        max_value=2030,
        widget=forms.NumberInput(attrs={
            'id': 'reg-grad-year',
            'placeholder': 'e.g. 2020'
        })
    )
    company = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'id': 'reg-company',
            'placeholder': 'e.g. Google'
        })
    )
    designation = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'id': 'reg-designation',
            'placeholder': 'e.g. Software Engineer'
        })
    )
    alumni_phone = forms.CharField(
        max_length=15,
        widget=forms.TextInput(attrs={
            'id': 'reg-alumni-phone',
            'placeholder': 'e.g. 9876543210'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'id': 'reg-password',
            'placeholder': '••••••••'
        })
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'id': 'reg-confirm-password',
            'placeholder': '••••••••'
        })
    )

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise ValidationError("A user with this username already exists.")
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("A user with this email address already exists.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")
        return cleaned_data

    def save(self):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password']
        )
        AlumniProfile.objects.create(
            user=user,
            graduation_year=self.cleaned_data['graduation_year'],
            company=self.cleaned_data.get('company'),
            designation=self.cleaned_data.get('designation'),
            department=self.cleaned_data['department'],
            phone=self.cleaned_data['alumni_phone'],
            approval_status='PENDING'
        )
        return user


class LoginForm(forms.Form):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'id': 'username',
            'placeholder': 'yourname@mitmysore.in'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'id': 'password',
            'placeholder': '••••••••'
        })
    )
    role = forms.CharField(
        widget=forms.HiddenInput(attrs={
            'id': 'user-role-input'
        })
    )
