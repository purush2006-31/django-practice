from django.shortcuts import render
from django.http import HttpResponse
def doctor(request):
    return HttpResponse("This is doctor")
# Create your views here.
