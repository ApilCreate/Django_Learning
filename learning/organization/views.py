from django.http import JsonResponse
from rest_framework import status
from rest_framework.decorators import api_view

from .models import Organization, Instructor, Course
from .serializers import OrganizationSerializer, InstructorSerializer, CourseSerializer


@api_view(['POST', 'GET', 'DELETE', 'PATCH'])
def organization_view(request):
    if request.method == 'POST':
        serializer = OrganizationSerializer(data=request.data)
        if serializer.is_valid():
            organization = serializer.save()
            return JsonResponse(
                {'message': 'Organization created successfully', 'organization_id': organization.id},
                status=status.HTTP_201_CREATED,
            )
        return JsonResponse({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'GET':
        organizations = Organization.objects.all()
        data = [{'id': org.id, 'name': org.name, 'description': org.description} for org in organizations]
        return JsonResponse(data, safe=False)

    # DELETE and PATCH both need an id
    organization_id = request.data.get('id')
    if not organization_id:
        return JsonResponse({'message': 'id is required'}, status=status.HTTP_400_BAD_REQUEST)

    organization = Organization.objects.filter(id=organization_id).first()
    if organization is None:
        return JsonResponse({'message': 'Organization not found'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'DELETE':
        organization.delete()
        return JsonResponse({'message': 'Organization deleted successfully'})

    # PATCH -> partial update, only the fields that were sent are changed
    serializer = OrganizationSerializer(organization, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return JsonResponse({'message': 'Updated Successfully', 'organization': serializer.data})
    return JsonResponse({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def create_org(request):
    serializer = OrganizationSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return JsonResponse(
            {'message': 'Organization created successfully', 'organization': serializer.data},
            status=status.HTTP_201_CREATED,
        )
    return JsonResponse({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def create_inst(request):
    serializer = InstructorSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return JsonResponse(
            {'message': 'Instructor created successfully', 'instructor': serializer.data},
            status=status.HTTP_201_CREATED,
        )
    return JsonResponse({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def create_course(request):
    serializer = CourseSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return JsonResponse(
            {'message': 'Course created successfully', 'course': serializer.data},
            status=status.HTTP_201_CREATED,
        )
    return JsonResponse({'errors': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def organization_list(request):
    # prefetch_related avoids one extra DB query per organization/instructor
    organizations = Organization.objects.prefetch_related('instructors__organization')
    serializer = OrganizationSerializer(organizations, many=True)
    return JsonResponse(serializer.data, safe=False)


@api_view(['GET'])
def instructor_list(request):
    instructors = Instructor.objects.select_related('organization').prefetch_related('courses')
    serializer = InstructorSerializer(instructors, many=True)
    return JsonResponse(serializer.data, safe=False)


@api_view(['GET'])
def course_list(request):
    courses = Course.objects.select_related('instructor__organization')
    serializer = CourseSerializer(courses, many=True)
    return JsonResponse(serializer.data, safe=False)
