from django import forms
from .models import Event, EventRegistration

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'time', 'venue']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Annual Alumni Meet 2026'
            }),
            'description': forms.Textarea(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white h-24',
                'placeholder': 'Describe the event schedule and details...'
            }),
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'
            }),
            'time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'
            }),
            'venue': forms.TextInput(attrs={
                'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white',
                'placeholder': 'e.g. Auditorium, MIT Campus'
            }),
        }

class EventRegistrationForm(forms.ModelForm):
    class Meta:
        model = EventRegistration
        fields = ['attendance_status', 'remarks']
        widgets = {
            'attendance_status': forms.Select(
                attrs={
                    'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white'
                }
            ),
            'remarks': forms.Textarea(
                attrs={
                    'class': 'block w-full px-4 py-3 border border-slate-200 rounded-xl text-sm font-semibold focus:outline-none focus:border-mit-green focus:ring-4 focus:ring-mit-green/10 transition-all duration-200 bg-white h-24',
                    'placeholder': 'Enter registration/attendance remarks...'
                }
            ),
        }
