from django.shortcuts import render
from .models import *

def task(request):
    return render(request, 'task.html')

def create(request):
    return render(request, 'create.html')