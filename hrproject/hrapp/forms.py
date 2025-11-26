from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['name', 'email', 'phone', 'hired_date', 'job_title', 'salary']
        widgets = {
            'hired_date': forms.DateInput(attrs={'type': 'date'})
        }
