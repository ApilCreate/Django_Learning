from django.test import TestCase
from .models import Department, Student


class SoftDeleteCascadeTests(TestCase):
    def test_deleting_department_hides_students(self):
        dept = Department.objects.create(title="IT", description="d")
        Student.objects.create(name="Ram", age=21, department=dept)

        dept.delete()

        self.assertEqual(Student.objects.count(), 0)
        self.assertEqual(Student.all_objects.count(), 1)
