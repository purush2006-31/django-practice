from django.shortcuts import render
from django.http import HttpResponse
def books(request):
    return HttpResponse("<h1>Books information</h1>")
# Create your views here.
