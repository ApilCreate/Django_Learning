from django.urls import path
from .views import view_students

urlpatterns = [
    path('std/', view_students),
]
