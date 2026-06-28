from django import forms
from .models import Department, Batch, Course, Company, JobCategory, EventCategory, SystemSetting

class SystemSettingForm(forms.ModelForm):
    class Meta:
        model = SystemSetting
        fields = [
            'college_name', 'college_logo', 'college_address', 'contact_number', 'email',
            'website', 'facebook_url', 'linkedin_url', 'twitter_url', 'academic_year',
            'default_profile_image', 'max_upload_size', 'allowed_file_types',
            'pagination_size', 'date_format', 'time_zone', 'maintenance_mode'
        ]
        widgets = {
            'college_name': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'college_logo': forms.FileInput(attrs={'class': 'block w-full text-xs font-semibold text-slate-500 file:mr-4 file:py-2.5 file:px-4 file:rounded-xl file:border-0 file:text-xs file:font-black file:bg-mit-green-light file:text-mit-green hover:file:bg-mit-green-light/80 file:cursor-pointer transition-all duration-200 cursor-pointer'}),
            'college_address': forms.Textarea(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white h-24'}),
            'contact_number': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'email': forms.EmailInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'website': forms.URLInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'facebook_url': forms.URLInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'linkedin_url': forms.URLInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'twitter_url': forms.URLInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'academic_year': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            
            'default_profile_image': forms.FileInput(attrs={'class': 'block w-full text-xs font-semibold text-slate-500 file:mr-4 file:py-2.5 file:px-4 file:rounded-xl file:border-0 file:text-xs file:font-black file:bg-mit-green-light file:text-mit-green hover:file:bg-mit-green-light/80 file:cursor-pointer transition-all duration-200 cursor-pointer'}),
            'max_upload_size': forms.NumberInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'allowed_file_types': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white', 'placeholder': 'e.g. pdf,doc,docx,png,jpg,jpeg'}),
            'pagination_size': forms.NumberInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'date_format': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'time_zone': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
            'maintenance_mode': forms.CheckboxInput(attrs={'class': 'rounded text-mit-green focus:ring-mit-green h-4 w-4 border-slate-300 transition duration-150 ease-in-out'}),
        }


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['code', 'name', 'is_active']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white', 'placeholder': 'e.g. CSE'}),
            'name': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white', 'placeholder': 'e.g. Computer Science & Engineering'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'rounded text-mit-green focus:ring-mit-green h-4 w-4 border-slate-300'}),
        }


class BatchForm(forms.ModelForm):
    class Meta:
        model = Batch
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white', 'placeholder': 'e.g. 2021-2025'}),
        }


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['code', 'name', 'department']
        widgets = {
            'code': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white', 'placeholder': 'e.g. CS101'}),
            'name': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white', 'placeholder': 'e.g. Introduction to Programming'}),
            'department': forms.Select(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'}),
        }


class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white', 'placeholder': 'e.g. Google'}),
        }


class JobCategoryForm(forms.ModelForm):
    class Meta:
        model = JobCategory
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white', 'placeholder': 'e.g. Software Development'}),
        }


class EventCategoryForm(forms.ModelForm):
    class Meta:
        model = EventCategory
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white', 'placeholder': 'e.g. Guest Lecture'}),
        }
