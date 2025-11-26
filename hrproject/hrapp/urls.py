from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_employee, name='add_employee'),
    path('high-salary/', views.high_salary_employees, name='high_salary'),
]
