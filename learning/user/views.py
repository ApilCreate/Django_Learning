from django.shortcuts import render
from .models import User, Profile
from rest_framework.decorators import api_view
from django.http import JsonResponse
from rest_framework import status
from .serializers import UserSerializer, ProfileSerializer

@api_view(['POST'])
def createUser(request):
    serializers = UserSerializer(data= request.data)
    if serializers.is_valid():
        serializers.save()
        return JsonResponse({"message": "User Created Successfully", "user_id": serializers.data.get("id")}, status=status.HTTP_201_CREATED)

    return JsonResponse(
            {"message": "Unable to create user. Please send a valid request"},
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(['POST'])
def createProfile(request):
    serializers = ProfileSerializer(data = request.data)
    if serializers.is_valid():
        serializers.save()
        return JsonResponse({"message": "Profile Created Successfully", "user": serializers.data.get("user"), "profileID" : serializers.data.get("id")}, status = status.HTTP_201_CREATED)

    return JsonResponse(
       {"message" : "Unable to create Profile please check what you sent"}, status = status.HTTP_400_BAD_REQUEST
    )