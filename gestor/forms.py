from django import forms
from .models import Organizer, Event


class OrganizerForm(forms.ModelForm):
    class Meta:
        model = Organizer
        fields = ['nombre', 'contacto']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'contacto': forms.TextInput(attrs={'class': 'form-control'}),
        }


class EventForm(forms.ModelForm):
    fecha = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )

    class Meta:
        model = Event
        fields = ['nombre', 'fecha', 'lugar', 'organizador']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'lugar': forms.TextInput(attrs={'class': 'form-control'}),
            'organizador': forms.Select(attrs={'class': 'form-control'}),
        }
