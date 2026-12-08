from django.urls import path
from .views import first_view, welcome, login, LoginClassView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('first/', first_view, name='first_view'),
    path('greeting/', welcome, name='greetings'),
    path('login/', login),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('login-class/', LoginClassView.as_view(), name='login_class_view'),
]