from django.core.management.base import BaseCommand
from django.db import connection
from django.db.models import Avg, Count, Q
from django.test.utils import CaptureQueriesContext

from studentmanagementsystem.models import Course, Department, Student


class Command(BaseCommand):
    help = "Run the ten Student Management System queries and print the SQL each one generates."

    def add_arguments(self, parser):
        parser.add_argument("--student-id", type=int, default=1, help="Student ID used by queries 2 and 7.")

    def handle(self, *args, **options):
        student_id = options["student_id"]

        queries = [
            ("1. Retrieve all students", lambda: list(Student.objects.all())),
            ("2. Retrieve a student by ID", lambda: Student.objects.filter(pk=student_id).first()),
            ("3. Find students older than 20", lambda: list(Student.objects.filter(age__gt=20))),
            ("4. Find students whose names contain 'ra'", lambda: list(Student.objects.filter(name__icontains="ra"))),
            ("5. Find students in the IT department", lambda: list(Student.objects.filter(department__title__iexact="IT"))),
            (
                "6. Count students in each department",
                lambda: list(
                    Department.objects.annotate(
                        # Count only active students; the join does not apply the manager's filter.
                        student_count=Count("students", filter=Q(students__is_deleted=False)),
                    ).values("title", "student_count")
                ),
            ),
            (
                "7. List the courses one student is enrolled in",
                lambda: list(Course.objects.filter(students__pk=student_id)),
            ),
            ("8. Find the average student age", lambda: Student.objects.aggregate(average_age=Avg("age"))),
            ("9. Sort students by age, oldest first", lambda: list(Student.objects.order_by("-age"))),
            (
                "10. Retrieve students with their department efficiently",
                lambda: list(Student.objects.select_related("department")),
            ),
        ]

        for title, run in queries:
            # CaptureQueriesContext records the SQL Django actually sends to the database.
            with CaptureQueriesContext(connection) as ctx:
                result = run()

            self.stdout.write(self.style.SUCCESS(f"\n{title}"))
            self.stdout.write(f"Result: {result}")
            if not result:
                self.stdout.write("(no matching rows)")
            for query in ctx.captured_queries:
                self.stdout.write(f"SQL: {query['sql']}")
