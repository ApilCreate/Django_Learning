from rest_framework import serializers
from .models import Organization, Instructor, Course


# ---------------------------------------------------------------------------
# Small "basic" serializers used only for nesting.
# They do NOT nest anything themselves, which breaks the
# Organization -> Instructor -> Organization -> ... infinite loop.
# ---------------------------------------------------------------------------
class OrganizationBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ["id", "name"]


class InstructorBasicSerializer(serializers.ModelSerializer):
    organization = OrganizationBasicSerializer(read_only=True)

    class Meta:
        model = Instructor
        fields = ["id", "name", "email", "organization"]


class CourseBasicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ["id", "name", "description"]


# ---------------------------------------------------------------------------
# Main serializers
# ---------------------------------------------------------------------------

# Organization Serializer
class OrganizationSerializer(serializers.ModelSerializer):
    # Reverse relationship: One Organization -> Many Instructors (read only)
    instructors = InstructorBasicSerializer(many=True, read_only=True)

    class Meta:
        model = Organization
        fields = ["id", "name", "description", "instructors", "created_at", "updated_at", "is_deleted", "deleted_at"]
        read_only_fields = ["created_at", "updated_at", "is_deleted", "deleted_at"]


# Instructor Serializer
class InstructorSerializer(serializers.ModelSerializer):
    # Write: send the organization id, e.g. {"organization": 1}
    organization = serializers.PrimaryKeyRelatedField(queryset=Organization.objects.all())
    # Read: show organization details
    organization_detail = OrganizationBasicSerializer(source="organization", read_only=True)

    # Reverse relationship: One Instructor -> Many Courses (read only)
    courses = CourseBasicSerializer(many=True, read_only=True)

    class Meta:
        model = Instructor
        fields = [
            "id",
            "name",
            "description",
            "email",
            "age",
            "organization",
            "organization_detail",
            "courses",
            "created_at",
            "updated_at",
            "is_deleted",
            "deleted_at",
        ]
        read_only_fields = ["created_at", "updated_at", "is_deleted", "deleted_at"]


# Course Serializer
class CourseSerializer(serializers.ModelSerializer):
    # Write: send the instructor id, e.g. {"instructor": 1}
    instructor = serializers.PrimaryKeyRelatedField(queryset=Instructor.objects.all())
    # Read: show instructor (and their organization) details
    instructor_detail = InstructorBasicSerializer(source="instructor", read_only=True)

    class Meta:
        model = Course
        fields = [
            "id",
            "name",
            "description",
            "instructor",
            "instructor_detail",
            "created_at",
            "updated_at",
            "is_deleted",
            "deleted_at",
        ]
        read_only_fields = ["created_at", "updated_at", "is_deleted", "deleted_at"]
