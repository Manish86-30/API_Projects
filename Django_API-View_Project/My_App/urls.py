from django.contrib import admin
from django.urls import path, include
from .views import studentapi

urlpatterns = [
    path('studentapi/', studentapi.as_view()),
    path('studentapi/<int:pk>/', studentapi.as_view()),
]
