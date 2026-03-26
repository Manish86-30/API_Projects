from django.contrib import admin
from django.urls import path
from .import views
from .views import *



urlpatterns = [
    path('', views.tasklist, name='tasklist'),
    path('taskdetail/<int:id>/', views.taskdetail, name='taskdetails'),
    path('taskcreate/', views.taskcreate, name='taskcreate'),
    path('taskupdate/<int:id>/', views.taskupdate, name='taskupdate'),
    path('taskpartialupdate/<int:id>/', views.taskpartialupdate, name='taskpartialupdate'),
    path('taskdelete/<int:id>/', views.taskdelete, name='taskdelete'),
]