from django.urls import path 
from .views import createProfile, createUser

urlpatterns = [
    path('profile/create/', createProfile),
    path('createuser/', createUser)
]