from django.urls import path, include
from .import views
from .views import *
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [
    path('', EmployeeListCreateAPIView.as_view()),
    path('employees/<int:pk>/', EmployeeRetrieveUpdateDeleteAPIView.as_view()),
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),
  
]