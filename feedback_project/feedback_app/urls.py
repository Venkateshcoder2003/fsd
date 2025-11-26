from django.urls import path
from . import views

urlpatterns = [
    path('', views.feedback_page, name='feedback_page'),
    path('submit/', views.submit_feedback, name='submit_feedback'),
    path('get_feedbacks/', views.get_feedbacks, name='get_feedbacks'),
]
