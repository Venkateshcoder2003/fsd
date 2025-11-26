from django import forms
from .models import FinalYearStudent

class StudentForm(forms.ModelForm):
    class Meta:
        model = FinalYearStudent
        fields = ['usn', 'name', 'company']
