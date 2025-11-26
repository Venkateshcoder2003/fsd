from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_student, name='add_student'),
    path('students/', views.show_students, name='show_students'),
    path('delete-unpaid/', views.delete_unpaid_students, name='delete_unpaid'),
]
