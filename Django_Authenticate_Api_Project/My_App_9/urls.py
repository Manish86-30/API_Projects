from django.urls import path, include
from .import views
from rest_framework.routers import DefaultRouter
#from rest_framework.authtoken.views import obtain_auth_token
#from .auth import CustomAuthToken
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView


router = DefaultRouter()
router.register(r'students', views.StudentViewSet)


urlpatterns = [
    #path('api-token-auth/', obtain_auth_token),
    path('', include(router.urls)),
    path('api', include('rest_framework.urls')),
    path('get-token/', TokenObtainPairView.as_view()),
    path('refresh-token/', TokenRefreshView.as_view()),
    path('verify-token/', TokenVerifyView.as_view()),
]
