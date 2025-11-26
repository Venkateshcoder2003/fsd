from django.shortcuts import render, redirect
from .forms import FacultyForm
from .models import Faculty

def add_faculty(request):
    if request.method == 'POST':
        form = FacultyForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('cse-professors')
    else:
        form = FacultyForm()
    return render(request, 'facultyapp/add_faculty.html', {'form': form})


def cse_professors(request):
    profs = Faculty.objects.filter(branch="CSE", title="Professor")
    return render(request, 'facultyapp/cse_professors.html', {'profs': profs})
