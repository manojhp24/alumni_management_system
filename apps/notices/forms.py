from django import forms
from .models import Notice

class NoticeForm(forms.ModelForm):
    class Meta:
        model = Notice
        fields = ['title', 'content', 'target_audience', 'category']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Semester Registration Notice'
            }),
            'content': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white h-28',
                'placeholder': 'Enter the notice content...'
            }),
            'target_audience': forms.Select(
                choices=[
                    ('ALL', 'All Audiences'),
                    ('STUDENT', 'Students Only'),
                    ('ALUMNI', 'Alumni Only'),
                ],
                attrs={
                    'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'
                }
            ),
            'category': forms.Select(
                choices=Notice.CATEGORY_CHOICES,
                attrs={
                    'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'
                }
            ),
        }
