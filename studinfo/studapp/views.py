from django.shortcuts import render, redirect
from .forms import StudentForm, UpdateGradeForm
from .models import Student

def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("show-students")
    else:
        form = StudentForm()
    return render(request, "studapp/add_student.html", {"form": form})


def update_grade(request):
    msg = ""
    if request.method == "POST":
        form = UpdateGradeForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            new_grade = form.cleaned_data['new_grade']

            try:
                student = Student.objects.get(name=name)
                student.grade = new_grade
                student.save()
                msg = f"Grade updated for {name}"
            except Student.DoesNotExist:
                msg = "Student not found!"
    else:
        form = UpdateGradeForm()

    return render(request, "studapp/update_grade.html", {"form": form, "msg": msg})


def show_students(request):
    students = Student.objects.all()
    return render(request, "studapp/show_students.html", {"students": students})
