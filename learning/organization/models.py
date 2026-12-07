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
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False, db_index=True)
    deleted_at = models.DateTimeField(null=True, blank=True)

    # objects is declared first, so it is the default manager.
    # It hides deleted rows, and related managers (e.g. organization.instructors)
    # use it too, so deleted children disappear from nested data.
    objects = SoftDeleteManager()
    # all_objects: every row, including deleted ones.
    all_objects = SoftDeleteQuerySet.as_manager()

    class Meta:
        abstract = True

    def delete(self, using=None, keep_parents=False):
        # Soft delete: keep the row, flag it as deleted.
        self.is_deleted = True
        self.deleted_at = timezone.now()
        self.save(update_fields=["is_deleted", "deleted_at", "updated_at"])

    def hard_delete(self, using=None, keep_parents=False):
        # Permanently remove the row (and cascade as normal).
        return super().delete(using=using, keep_parents=keep_parents)

    def restore(self):
        self.is_deleted = False
        self.deleted_at = None
        self.save(update_fields=["is_deleted", "deleted_at", "updated_at"])


class Organization(SoftDeleteModel):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name

    def delete(self, using=None, keep_parents=False):
        # Soft delete the instructors (and their courses) together with the organization.
        for instructor in self.instructors.all():
            instructor.delete()
        super().delete(using=using, keep_parents=keep_parents)


class Instructor(SoftDeleteModel):
    name = models.CharField(max_length=120)
    description = models.TextField()
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name="instructors")

    def __str__(self):
        return self.name

    def delete(self, using=None, keep_parents=False):
        # Soft delete the instructor's courses too.
        self.courses.all().delete()
        super().delete(using=using, keep_parents=keep_parents)


class Course(SoftDeleteModel):
    name = models.CharField(max_length=120)
    description = models.TextField()
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE, related_name="courses")

    def __str__(self):
        return self.name
