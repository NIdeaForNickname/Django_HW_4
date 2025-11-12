from django.urls import path
from . import views

urlpatterns = [
    path('', views.day_tasks, name='index'),
]