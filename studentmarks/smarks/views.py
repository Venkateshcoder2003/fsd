from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student

def add_student(request):
    print("Rendering add_student page...")
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('low_cie_students')
    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form': form})

def low_cie_students(request):
    students = Student.objects.filter(cie_marks__lt=20)
    return render(request, 'low_cie_students.html', {'students': students})
