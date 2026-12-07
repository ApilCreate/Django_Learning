from rest_framework import status
from rest_framework.test import APITestCase
from .models import Teaching


class TeachingTests(APITestCase):
    def test_get_cannot_create_teacher(self):
        response = self.client.get("/teacher/create/")
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)
        self.assertEqual(Teaching.objects.count(), 0)

    def test_create_and_list_teacher(self):
        data = {"name": "Ram", "faculty": "Science", "shift": "Day"}
        response = self.client.post("/teacher/create/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        response = self.client.get("/teacher/retrive/")
        self.assertEqual(response.json()[0]["name"], "Ram")

    def test_create_with_missing_fields_returns_400(self):
        response = self.client.post("/teacher/create/", {"name": "Ram"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
