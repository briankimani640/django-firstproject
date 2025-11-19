from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# Create views as simple functions

def home(request): #request is simply a parameter that caters for the action to be handled  : default is get
    return HttpResponse("Hello, Django Developer!!")
