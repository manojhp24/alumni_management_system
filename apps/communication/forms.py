from django import forms
from .models import CommunicationRequest

class CommunicationRequestForm(forms.ModelForm):
    class Meta:
        model = CommunicationRequest
        fields = ['subject', 'message', 'request_type']
        widgets = {
            'subject': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Request for Mentorship on Web Development'
            }),
            'message': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white h-32',
                'placeholder': 'Describe your mentorship goals, expectations, and any details...'
            }),
            'request_type': forms.Select(
                choices=CommunicationRequest.TYPE_CHOICES,
                attrs={
                    'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-orange focus:ring-4 focus:ring-mit-orange/10 transition-all duration-200 bg-white'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        self.student = kwargs.pop('student', None)
        self.alumni = kwargs.pop('alumni', None)
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        if self.student and self.alumni:
            exists = CommunicationRequest.objects.filter(
                student=self.student,
                alumni=self.alumni,
                status='PENDING'
            ).exists()
            if exists:
                raise forms.ValidationError("You already have a pending communication request sent to this alumni.")
        return cleaned_data
