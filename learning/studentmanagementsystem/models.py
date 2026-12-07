from django.db import models
from django.utils import timezone


class SoftDeleteQuerySet(models.QuerySet):
    def delete(self):
        # Soft delete: mark rows as deleted instead of removing them.
        return self.update(is_deleted=True, deleted_at=timezone.now())

    def hard_delete(self):
        # Permanently remove rows from the database.
        return super().delete()

    def alive(self):
        return self.filter(is_deleted=False)

    def dead(self):
        return self.filter(is_deleted=True)


class SoftDeleteManager(models.Manager):
    """Default manager: hides soft-deleted rows."""

    def get_queryset(self):
        return SoftDeleteQuerySet(self.model, using=self._db).filter(is_deleted=False)


class SoftDeleteModel(models.Model):
    is_deleted = models.BooleanField(default=False, db_index=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    # objects: only active rows. all_objects: every row, including deleted.
    objects = SoftDeleteManager()
    all_objects = SoftDeleteQuerySet.as_manager()

    class Meta:
        abstract = True

    def delete(self, using=None, keep_parents=False):
        # Soft delete: keep the row, flag it as deleted.
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=["is_deleted", "deleted_at"])

    def hard_delete(self, using=None, keep_parents=False):
        # Permanently remove the row (and cascade as normal).
        return super().delete(using=using, keep_parents=keep_parents)

    def restore(self):
        self.is_deleted = False
        self.deleted_at = None
        self.save(update_fields=["is_deleted", "deleted_at"])


class Department(SoftDeleteModel):
    title = models.CharField(max_length=50)
    description = models.TextField(max_length=150)

    def __str__(self):
        return self.title

    def delete(self, using=None, keep_parents=False):
        # Soft delete the department's students too.
        self.students.all().delete()
        super().delete(using=using, keep_parents=keep_parents)


class Student(SoftDeleteModel):
    name = models.CharField(max_length=120)
    age = models.IntegerField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="students")

    def __str__(self):
        return self.name


class Course(SoftDeleteModel):
    subject = models.CharField(max_length=50)
    description = models.TextField(max_length=150)
    students = models.ManyToManyField(Student, related_name="courses")

    def __str__(self):
        return self.subject
