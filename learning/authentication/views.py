from django.contrib.auth import authenticate, login as auth_login
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def first_view(request):
    return Response({"message": "Hello World"})


@api_view(['GET'])
def welcome(request):
    return Response({"greetings": "Welcome to Django Class"})


@api_view(['POST'])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(request, username=username, password=password)
    if user is None:
        return Response({'message': 'Invalid Credentials'}, status=status.HTTP_401_UNAUTHORIZED)

    auth_login(request, user)
    return Response({'message': 'Login Successful'})
