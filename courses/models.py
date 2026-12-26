from django.db import models
from django.conf import settings


# Create your models here.

class Category(models.Model):

    name =models.CharField(max_length=100,unique=True)

    slug = models.SlugField(max_length=120,unique=True)

    description = models.TextField(blank=True)

    created_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Course(models.Model):

    class Level(models.TextChoices):
        BEGINNER = "beginner", "Beginner"
        INTERMEDIATE = "intermediate", "Intermediate"
        ADVANCED = "advanced", "Advanced"

    class Status(models.TextChoices):

        DRAFT= "draft","Draft"
        PUBLISHED = "published","Published"

    title = models.CharField(max_length=200)

    slug = models.SlugField(max_length=220,unique=True)


    description = models.TextField()

    instructor = models.ForeignKey(settings.AUTH_USER_MODEL,
                                   on_delete=models.PROTECT,
                                   related_name="courses"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="courses"
    )

    thumbnail = models.ImageField(
        upload_to="course_thumbnails/",
        blank=True,
        null=True
    )

    level = models.CharField(
        max_length=15,
        choices=Level.choices,
        default=Level.BEGINNER

    )


    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.DRAFT
    )


    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    published_at = models.DateTimeField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.title


class Section(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="sections"
    )

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    order = models.PositiveIntegerField(default=1)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order"]

        constraints = [
            models.UniqueConstraint(
                fields=["course", "order"],
                name="unique_section_order_per_course"
            )
        ]

    def __str__(self):
        return f"{self.course.title} - {self.title}"


class Lesson(models.Model):

    section = models.ForeignKey(
          Section,
          on_delete=models.CASCADE,
          related_name="lessons"
    )

    title = models.CharField(max_length=200)

    content = models.TextField(blank=True)

    video_url = models.URLField(blank=True)

    attachment = models.FileField(
        upload_to="lesson_attachments/",
        blank=True,
        null=True
    )

    duration = models.PositiveBigIntegerField(default=
                                              0,
                                              help_text="Duration in minutes")


    order = models.PositiveIntegerField(default=1)

    is_preview = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order"]
        constraints = [
            models.UniqueConstraint(
                fields=["section", "order"],
                name="unique_lesson_order_per_section"
            )
        ]

    def __str__(self):
        return self.title

