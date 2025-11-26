from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.http import HttpResponse


def biodata_form(request):
    return render(request, 'biodata_form.html')


def display_biodata(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")

        context = {
            "name": name,
            "age": age,
            "email": email,
            "phone": phone,
            "address": address,
        }

        return render(request, 'display_biodata.html', context)
    else:
        return HttpResponse("Invalid request")
