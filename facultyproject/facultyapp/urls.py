from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_faculty, name='add-faculty'),
    path('cse-professors/', views.cse_professors, name='cse-professors'),
]
