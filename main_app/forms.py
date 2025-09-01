from django import forms
from .models import Owner,Car

class OwnerForm(forms.ModelForm):
    class Meta:
        model = Owner
        fields = ['name','age' ]

class CarForm(forms.ModelForm):
    class Meta: 
        model = Car
        fields = ['model','model_year','owner']
