from django import forms
from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['subject', 'category', 'message']
        widgets = {
            'subject': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none transition-all duration-200 bg-white',
                'placeholder': 'e.g. Issue with alumni directory load times'
            }),
            'message': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none transition-all duration-200 bg-white h-32',
                'placeholder': 'Explain your feedback, issue, suggestion, or complaint in detail...'
            }),
            'category': forms.Select(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none transition-all duration-200 bg-white'
            }),
        }

    def __init__(self, *args, **kwargs):
        role = kwargs.pop('role', 'student')
        super().__init__(*args, **kwargs)
        color_class = 'mit-orange' if role == 'student' else 'mit-blue'
        for field_name in self.fields:
            existing_class = self.fields[field_name].widget.attrs.get('class', '')
            self.fields[field_name].widget.attrs['class'] = (
                f"{existing_class} focus:border-{color_class} focus:ring-4 focus:ring-{color_class}/10"
            )

class AdminFeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['status', 'admin_remarks']
        widgets = {
            'status': forms.Select(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'
            }),
            'admin_remarks': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white h-24',
                'placeholder': 'Add internal remarks, action items, or resolution details...'
            }),
        }
