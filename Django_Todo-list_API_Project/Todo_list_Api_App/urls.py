from django.urls import path, include

from .views import TodoViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register("", TodoViewSet, basename="todos")


urlpatterns = [
    path('', include(router.urls)),
]





"""

from .views import ListTodo, DetailTodo


urlpatterns = [
    path("", ListTodo.as_view()),
    path("<int:pk>/", DetailTodo.as_view()),
]

"""