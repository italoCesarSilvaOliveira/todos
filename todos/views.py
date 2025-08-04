from django.shortcuts import render
from django.http import HttpResponse

def home(request):
  return HttpResponse("<h1>Ola Italao da massa!</h1>")
