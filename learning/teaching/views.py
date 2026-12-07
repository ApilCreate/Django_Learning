from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Teaching
from .serializers import TeachingSerializer


@api_view(['POST'])
def create_teacher(request):
    serializer = TeachingSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def retrive_teacher(request):
    teachers = Teaching.objects.all()
    serializer = TeachingSerializer(teachers, many=True)
    return Response(serializer.data)


@api_view(['PATCH'])
def update_teacher(request, pk):
    teacher = get_object_or_404(Teaching, pk=pk)
    serializer = TeachingSerializer(teacher, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_teacher(request, pk):
    teacher = get_object_or_404(Teaching, pk=pk)
    teacher.delete()
    return Response({"message": "Teacher successfully deleted"})
