from rest_framework import status
from rest_framework.test import APITestCase
from .models import Students


class StudentsTests(APITestCase):
    def test_create_with_missing_fields_returns_400(self):
        response = self.client.post("/student/std/", {"first_name": "Sita"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_patch_with_bad_age_returns_400(self):
        student = Students.objects.create(
            first_name="Sita", last_name="Rai", age=20, grade=10, address="Ktm", contact=9800000000
        )
        response = self.client.patch("/student/std/", {"id": student.id, "age": "abc"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
