from django.shortcuts import render, redirect
from .forms import EmployeeForm
from .models import Employee

def add_employee(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_employee')
    else:
        form = EmployeeForm()

    return render(request, "hrapp/add_employee.html", {"form": form})


def high_salary_employees(request):
    employees = Employee.objects.filter(salary__gt=50000)
    return render(request, "hrapp/high_salary.html", {"employees": employees})
