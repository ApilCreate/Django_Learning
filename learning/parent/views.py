from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Parent
from .serializers import ParentSerializer


@api_view(['GET'])
def view_parent(request):
    parents = Parent.objects.all()
    serializer = ParentSerializer(parents, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def get_parent(request, pk):
    parent = get_object_or_404(Parent, pk=pk)
    serializer = ParentSerializer(parent)
    return Response(serializer.data)


@api_view(['POST'])
def create_parent_entry(request):
    serializer = ParentSerializer(data=request.data)
    if serializer.is_valid():
        parent = serializer.save()
        return Response(
            {"message": "Parent Id Created Successfully!!", "Parent_Id": parent.id},
            status=status.HTTP_201_CREATED,
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
def update_parent(request, pk):
    parent = get_object_or_404(Parent, pk=pk)
    serializer = ParentSerializer(parent, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_parent(request, pk):
    parent = get_object_or_404(Parent, pk=pk)
    parent.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
