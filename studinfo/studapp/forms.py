from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'usn', 'dept', 'grade']


class UpdateGradeForm(forms.Form):
    name = forms.CharField(max_length=100)
    new_grade = forms.CharField(max_length=5)
