from django.shortcuts import render
from .models import Author, Book
from .serializers import BookSerializer, AuthorSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication


# @api_view(["GET", "POST"])
# def author_list(request):

#     if request.method == "GET":

#         authors = Author.objects.all()

#         return Response(

#             AuthorSerializer(authors, many=True).data)

#     s = AuthorSerializer(data=request.data)

#     s.is_valid(raise_exception=True)

#     s.save(created_by=request.user)

#     return Response(s.data, status=201)

class author_list(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def get(self, request):
        data = request.data
        serializer = AuthorSerializer(data, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AuthorSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=201)

class BookList(APIView):
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]
    def get(self, request):
        data = request.data
        serializer = BookSerializer(data, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=201)