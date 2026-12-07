
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Department, Student, Course
from .serializers import (
    DepartmentSerializer,
    StudentSerializer,
    CourseSerializer
)

@api_view(["GET", "POST"])
def department_list(request):

    # GET: Get all departments
    if request.method == "GET":

        departments = Department.objects.prefetch_related("students")

        serializer = DepartmentSerializer(
            departments,
            many=True
        )

        return Response(serializer.data)

    # POST: Create a department
    elif request.method == "POST":

        serializer = DepartmentSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def department_detail(request, pk):

    try:
        department = Department.objects.get(pk=pk)

    except Department.DoesNotExist:
        return Response(
            {"error": "Department not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    # GET: Get one department
    if request.method == "GET":

        serializer = DepartmentSerializer(department)

        return Response(serializer.data)

    # PUT/PATCH: Update department
    elif request.method in ["PUT", "PATCH"]:

        serializer = DepartmentSerializer(
            department,
            data=request.data,
            partial=(request.method == "PATCH")
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE: Soft delete department
    elif request.method == "DELETE":

        department.delete()

        return Response(
            {"message": "Department deleted successfully"},
            status=status.HTTP_200_OK
        )

# STUDENT VIEWS

@api_view(["GET", "POST"])
def student_list(request):

    # GET: Get all students
    if request.method == "GET":

        students = Student.objects.select_related("department").prefetch_related("courses")

        serializer = StudentSerializer(
            students,
            many=True
        )

        return Response(serializer.data)

    # POST: Create a student
    elif request.method == "POST":

        serializer = StudentSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def student_detail(request, pk):

    try:
        student = Student.objects.get(pk=pk)

    except Student.DoesNotExist:
        return Response(
            {"error": "Student not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    # GET: Get one student
    if request.method == "GET":

        serializer = StudentSerializer(student)

        return Response(serializer.data)

    # PUT/PATCH: Update student
    elif request.method in ["PUT", "PATCH"]:

        serializer = StudentSerializer(
            student,
            data=request.data,
            partial=(request.method == "PATCH")
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE: Soft delete student
    elif request.method == "DELETE":

        student.delete()

        return Response(
            {"message": "Student deleted successfully"},
            status=status.HTTP_200_OK
        )

# COURSE VIEWS

@api_view(["GET", "POST"])
def course_list(request):

    # GET: Get all courses
    if request.method == "GET":

        courses = Course.objects.prefetch_related("students")

        serializer = CourseSerializer(
            courses,
            many=True
        )

        return Response(serializer.data)

    # POST: Create a course
    elif request.method == "POST":

        serializer = CourseSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(["GET", "PUT", "PATCH", "DELETE"])
def course_detail(request, pk):

    try:
        course = Course.objects.get(pk=pk)

    except Course.DoesNotExist:
        return Response(
            {"error": "Course not found"},
            status=status.HTTP_404_NOT_FOUND
        )

    # GET: Get one course
    if request.method == "GET":

        serializer = CourseSerializer(course)

        return Response(serializer.data)

    # PUT/PATCH: Update course
    elif request.method in ["PUT", "PATCH"]:

        serializer = CourseSerializer(
            course,
            data=request.data,
            partial=(request.method == "PATCH")
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE: Soft delete course
    elif request.method == "DELETE":

        course.delete()

        return Response(
            {"message": "Course deleted successfully"},
            status=status.HTTP_200_OK
        )
