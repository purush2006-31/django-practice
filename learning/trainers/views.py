from django.shortcuts import render
from django.http import HttpResponse
def trainers(request):
    return HttpResponse("<h1>Trainers dashboard</h1>")
# Create your views here.
