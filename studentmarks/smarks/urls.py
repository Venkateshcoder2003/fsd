from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student, name='add_student'),
    path('low_cie/', views.low_cie_students, name='low_cie_students'),
]
