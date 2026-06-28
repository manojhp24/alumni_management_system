from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import StudentProfile, AlumniProfile

class StudentProfileForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white',
            'placeholder': 'First Name'
        })
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white',
            'placeholder': 'Last Name'
        })
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white',
            'placeholder': 'name@email.com'
        })
    )

    class Meta:
        model = StudentProfile
        fields = ['usn', 'department', 'batch', 'phone', 'profile_picture', 'bio']
        widgets = {
            'usn': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white',
                'placeholder': 'USN (e.g. 4MH20CS001)'
            }),
            'department': forms.Select(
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
                attrs={
                    'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white'
                }
            ),
            'batch': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. 2022-2026'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. 9876543210'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white h-28',
                'placeholder': 'Tell us about yourself...'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        try:
            from apps.settings_app.models import Department
            depts = Department.objects.filter(is_active=True)
            if depts.exists():
                choices = [('', 'Select Department')] + [(d.code, d.name) for d in depts]
                self.fields['department'].choices = choices
        except Exception:
            pass
        if self.instance and self.instance.user:
            self.fields['first_name'].initial = self.instance.user.first_name
            self.fields['last_name'].initial = self.instance.user.last_name
            self.fields['email'].initial = self.instance.user.email

    def clean_email(self):
        email = self.cleaned_data.get('email')
        user = self.instance.user
        if User.objects.filter(email=email).exclude(pk=user.pk).exists():
            raise ValidationError("This email is already in use by another user.")
        return email

    def save(self, commit=True):
        profile = super().save(commit=False)
        user = profile.user
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            profile.save()
        return profile


class AlumniProfileForm(forms.ModelForm):
    first_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
            'placeholder': 'First Name'
        })
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
            'placeholder': 'Last Name'
        })
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
            'placeholder': 'name@email.com'
        })
    )

    class Meta:
        model = AlumniProfile
        fields = ['department', 'graduation_year', 'company', 'designation', 'linkedin_url', 'phone', 'profile_picture', 'bio', 'achievements']
        widgets = {
            'department': forms.Select(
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
                attrs={
                    'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                }
            ),
            'graduation_year': forms.NumberInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. 2020'
            }),
            'company': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Google'
            }),
            'designation': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Software Engineer'
            }),
            'linkedin_url': forms.URLInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. https://linkedin.com/in/username'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. 9876543210'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white h-24',
                'placeholder': 'Tell us about yourself...'
            }),
            'achievements': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white h-24',
                'placeholder': 'List your professional achievements...'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        try:
            from apps.settings_app.models import Department
            depts = Department.objects.filter(is_active=True)
            if depts.exists():
                choices = [('', 'Select Department')] + [(d.code, d.name) for d in depts]
                self.fields['department'].choices = choices
        except Exception:
            pass
        if self.instance and self.instance.user:
            self.fields['first_name'].initial = self.instance.user.first_name
            self.fields['last_name'].initial = self.instance.user.last_name
            self.fields['email'].initial = self.instance.user.email

    def clean_email(self):
        email = self.cleaned_data.get('email')
        user = self.instance.user
        if User.objects.filter(email=email).exclude(pk=user.pk).exists():
            raise ValidationError("This email is already in use by another user.")
        return email

    def save(self, commit=True):
        profile = super().save(commit=False)
        user = profile.user
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            profile.save()
        return profile


class AdminAlumniProfileEditForm(AlumniProfileForm):
    approval_status = forms.ChoiceField(
        choices=AlumniProfile.STATUS_CHOICES,
        widget=forms.Select(attrs={
            'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white',
        })
    )

    class Meta(AlumniProfileForm.Meta):
        fields = AlumniProfileForm.Meta.fields + ['approval_status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Update widgets focus styles to green
        for field_name in self.fields:
            if field_name not in ['first_name', 'last_name', 'email', 'approval_status']:
                self.fields[field_name].widget.attrs['class'] = self.fields[field_name].widget.attrs.get('class', '').replace('focus:border-mit-blue', 'focus:border-mit-green').replace('focus:ring-mit-blue/10', 'focus:ring-mit-green/10')
            elif field_name in ['first_name', 'last_name', 'email']:
                self.fields[field_name].widget.attrs['class'] = self.fields[field_name].widget.attrs.get('class', '').replace('focus:border-mit-blue', 'focus:border-mit-green').replace('focus:ring-mit-blue/10', 'focus:ring-mit-green/10')
