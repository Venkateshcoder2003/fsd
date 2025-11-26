from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import FinalYearStudent

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('amazon-students')
    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form': form})

def amazon_students(request):
    students = FinalYearStudent.objects.filter(company="Amazon")
    return render(request, 'amazon_students.html', {'students': students})
