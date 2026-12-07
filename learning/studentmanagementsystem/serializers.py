from rest_framework import serializers
from .models import Department, Student, Course

class DepartmentBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id", "title"]


class StudentBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["id", "name", "age"]


class CourseBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ["id", "subject", "description"]


# Department
class DepartmentSerializer(serializers.ModelSerializer):

    students = StudentBasicSerializer(many=True, read_only=True)

    class Meta:
        model = Department
        fields = ["id", "title", "description", "students", "is_deleted", "deleted_at"]
        read_only_fields = ["is_deleted", "deleted_at"]


# Student
class StudentSerializer(serializers.ModelSerializer):
    # Write: send the department id, e.g. {"department": 1}
    department = serializers.PrimaryKeyRelatedField(queryset=Department.objects.all())
    # Read: show department details
    department_detail = DepartmentBasicSerializer(source="department", read_only=True)
    # Reverse M2M: one Student -> many Courses (read only)
    courses = CourseBasicSerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = [
            "id",
            "name",
            "age",
            "department",
            "department_detail",
            "courses",
            "is_deleted",
            "deleted_at",
        ]
        read_only_fields = ["is_deleted", "deleted_at"]


# Course
class CourseSerializer(serializers.ModelSerializer):
    # Write: send a list of student ids, e.g. {"students": [1, 2]}
    students = serializers.PrimaryKeyRelatedField(
        queryset=Student.objects.all(), many=True
    )
    # Read: show enrolled students' details
    student_details = StudentBasicSerializer(source="students", many=True, read_only=True)

    class Meta:
        model = Course
        fields = [
            "id",
            "subject",
            "description",
            "students",
            "student_details",
            "is_deleted",
            "deleted_at",
        ]
        read_only_fields = ["is_deleted", "deleted_at"]

