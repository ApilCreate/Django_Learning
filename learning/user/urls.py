from django.urls import path
from .views import create_profile, create_user

urlpatterns = [
    path('profile/create/', create_profile),
    path('createuser/', create_user),
]
