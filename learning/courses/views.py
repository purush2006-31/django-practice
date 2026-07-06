from django.shortcuts import render
from django.http import HttpResponse
def courses(request):
    return HttpResponse("<h1>Available Courses</h1>")
# Create your views here.
