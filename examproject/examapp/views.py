from django.shortcuts import render
from .forms import StudentForm
from .models import Student

def add_student(request):
    form = StudentForm()
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
    return render(request, "add_student.html", {"form": form})

def o_grade_students(request):
    students = Student.objects.filter(grade="O")
    return render(request, "o_grade_students.html", {"students": students})
