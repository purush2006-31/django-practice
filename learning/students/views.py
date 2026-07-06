from django.shortcuts import render
from django.http import HttpResponse
def students(request):
    return HttpResponse("<h1>Students dashboard</h1>")
# Create your views here.
