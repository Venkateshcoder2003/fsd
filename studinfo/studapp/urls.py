from django.urls import path
from . import views

urlpatterns = [
    path("add/", views.add_student, name="add-student"),
    path("update/", views.update_grade, name="update-grade"),
    path("show/", views.show_students, name="show-students"),
]
