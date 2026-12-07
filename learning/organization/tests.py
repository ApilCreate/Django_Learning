from django.test import TestCase
from .models import Organization, Instructor, Course


class SoftDeleteCascadeTests(TestCase):
    def test_deleting_organization_hides_instructors_and_courses(self):
        org = Organization.objects.create(name="Org", description="d")
        inst = Instructor.objects.create(name="I", description="d", email="i@example.com", age=30, organization=org)
        Course.objects.create(name="C", description="d", instructor=inst)

        org.delete()

        self.assertEqual(Instructor.objects.count(), 0)
        self.assertEqual(Course.objects.count(), 0)
        # Rows are still in the database (soft delete)
        self.assertEqual(Course.all_objects.count(), 1)
