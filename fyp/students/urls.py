from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_student, name='add-student'),
    path('amazon/', views.amazon_students, name='amazon-students'),
]
