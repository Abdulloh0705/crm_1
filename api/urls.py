from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import *
router = DefaultRouter()
router.register('teachers',TeacherView,basename='teachers')
urlpatterns = [
    path("login/",LoginView.as_view(), name="login"),
    path('',include(router.urls)),
]