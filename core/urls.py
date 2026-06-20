from core.views import *
from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.task, name='task'),
    path('create/', views.create, name='create')
]