from datetime import datetime

from django import forms
from django.core.exceptions import ValidationError

from .models import Movie


class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        # fields = '__all__'
        fields = ['name', 'poster', 'year', 'video', 'description']
        exclude = ['views']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Nomi',
                'class': 'form-control',
            }),
            'poster': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'year': forms.NumberInput(attrs={
                'class': 'form-control'
            }),
            'video': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'description': forms.TextInput(attrs={
                'class': 'form-control'
            }),
        }