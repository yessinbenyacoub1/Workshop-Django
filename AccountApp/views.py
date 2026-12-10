from django.http import HttpResponse
from django.shortcuts import render
from django.utils.html import escape


def index(request):
    return HttpResponse("Hello")


def hello(request, name):
    return HttpResponse(f"Hello {escape(name)}")

from .models import Doctor


def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, "Account/doctor_list.html", {"doctors": doctors})