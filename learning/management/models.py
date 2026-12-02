from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    enrollment_data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Course(models.Model):
    title = models.CharField(max_length=25)
    description = models.TextField(max_length=150)
    students = models.ManyToManyField(Student, related_name='courses')
    created_at = models.DateTimeField(auto_now_add=True)
    updates_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title