from django.urls import path
from .import views



urlpatterns = [
    path('student/', views.Studentlistcreate.as_view()),
    #path('studentcreate/', views.Studentcreate.as_view()),
    path('studentall/<int:pk>/', views.Studentall.as_view()),
    #path('studentdestroy/<int:pk>/', views.StudentRetrievedestroy.as_view()),
    #path('studentdestroy/<int:pk>/', views.StudentDestroy.as_view()),
]