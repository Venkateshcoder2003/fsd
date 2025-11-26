from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.http import JsonResponse
from .models import Feedback

def feedback_page(request):
    return render(request, 'feedback.html')

def submit_feedback(request):
    if request.method == "POST":
        name = request.POST.get('name')
        feedback = request.POST.get('feedback')
        fb = Feedback.objects.create(name=name, feedback=feedback)
        return JsonResponse({'name': fb.name, 'feedback': fb.feedback})
    return JsonResponse({'error': 'Invalid request'}, status=400)

def get_feedbacks(request):
    feedbacks = Feedback.objects.all().values('name', 'feedback')
    return JsonResponse(list(feedbacks), safe=False)
