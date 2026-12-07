from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Students
from .serializers import StudentsSerializer


@api_view(['GET', 'POST', 'PATCH', 'DELETE'])
def view_students(request):
    if request.method == "GET":
        students = Students.objects.all()
        serializer = StudentsSerializer(students, many=True)
        return Response(serializer.data)

    if request.method == "POST":
        serializer = StudentsSerializer(data=request.data)
        if serializer.is_valid():
            student = serializer.save()
            return Response(
                {"message": "New Student Record Created Successfully", "student_id": student.id},
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # PATCH and DELETE need the student id in the request body
    student_id = request.data.get('id')
    if not student_id:
        return Response({"message": "id is required"}, status=status.HTTP_400_BAD_REQUEST)
    student = get_object_or_404(Students, id=student_id)

    if request.method == "PATCH":
        serializer = StudentsSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Student updated successfully", "student": serializer.data})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    student.delete()
    return Response({"message": "Student deleted successfully"})
