from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, world. You're at the polls index.")

def hello_world(request):
    return HttpResponse("Vítejte tady.")

def wukong(request):
    return HttpResponse("Son Wukong :)")