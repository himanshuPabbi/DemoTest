from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Todo List Home Page</h1><p>The URLs are now connected!</p>")