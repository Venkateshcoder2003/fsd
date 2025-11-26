from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('show_students')
    else:
        form = StudentForm()
    return render(request, "add_student.html", {"form": form})


def show_students(request):
    students = Student.objects.all()
    return render(request, "show_students.html", {"students": students})


def delete_unpaid_students(request):
    Student.objects.filter(exam_fee=0).delete()
    return redirect('show_students')
