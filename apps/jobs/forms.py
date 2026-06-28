from django import forms
from .models import Job, JobApplication

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            'title', 'company', 'location', 'job_type', 
            'experience_required', 'salary', 'skills_required', 
            'description', 'last_date', 'status'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Software Engineer'
            }),
            'company': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Google'
            }),
            'location': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Bangalore, India (or Remote)'
            }),
            'job_type': forms.Select(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white'
            }),
            'experience_required': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. 2+ years, or Freshers'
            }),
            'salary': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Rs. 8,00,000 - 12,00,000 LPA'
            }),
            'skills_required': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Python, Django, HTML, CSS (comma separated)'
            }),
            'description': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white h-32',
                'placeholder': 'Detailed job description, responsibilities, and benefits...'
            }),
            'last_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white'
            }),
            'status': forms.Select(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-blue focus:ring-4 focus:ring-mit-blue/10 transition-all duration-200 bg-white'
            }),
        }


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = ['resume', 'cover_letter']
        widgets = {
            'resume': forms.FileInput(attrs={
                'class': 'block w-full text-xs font-semibold text-slate-500 file:mr-4 file:py-2.5 file:px-4 file:rounded-xl file:border-0 file:text-xs file:font-black file:bg-mit-orange-light file:text-mit-orange hover:file:bg-mit-orange-light/80 file:cursor-pointer transition-all duration-200 cursor-pointer',
                'accept': '.pdf,.doc,.docx'
            }),
            'cover_letter': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white h-32',
                'placeholder': 'Explain why you are a good fit for this role...'
            }),
        }

    def clean_resume(self):
        resume = self.cleaned_data.get('resume')
        if resume:
            ext = resume.name.split('.')[-1].lower()
            if ext not in ['pdf', 'doc', 'docx']:
                raise forms.ValidationError("Only PDF and Word (.doc, .docx) formats are supported for resumes.")
        return resume
