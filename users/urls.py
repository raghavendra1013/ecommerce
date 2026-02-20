from django.urls import path
from .views import registerUser
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    path('register/', registerUser),
    path('login/', TokenObtainPairView.as_view()),
]