
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils import timezone

from courses.models import Category, Course, Section, Lesson
from enrollments.models import Enrollment


User = get_user_model()


class Command(BaseCommand):

    help = "Populate the database with realistic sample data"

    @transaction.atomic
    def handle(self, *args, **options):

        self.stdout.write("Starting database population...")

        # --------------------------------------------------
        # 1. CREATE CATEGORIES
        # --------------------------------------------------

        category_data = [
            ("Programming", "programming", "Programming languages and concepts."),
            ("Web Development", "web-development", "Frontend and backend development."),
            ("Database Management", "database-management", "SQL and database technologies."),
            ("Data Science", "data-science", "Data analysis and machine learning."),
            ("Cybersecurity", "cybersecurity", "Security and network protection."),
            ("Cloud Computing", "cloud-computing", "Cloud platforms and infrastructure."),
        ]

        categories = {}

        for name, slug, description in category_data:

            category, created = Category.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "description": description,
                }
            )

            categories[slug] = category

        self.stdout.write(
            self.style.SUCCESS("Categories created.")
        )

        # --------------------------------------------------
        # 2. CREATE INSTRUCTORS
        # --------------------------------------------------

        instructors = []

        for i in range(1, 6):

            username = f"demo_instructor_{i:02d}"

            instructor, created = User.objects.get_or_create(
                username=username,
                defaults={
                    "email": f"{username}@example.com",
                    "first_name": f"Instructor{i}",
                    "last_name": "Demo",
                    "role": User.Role.INSTRUCTOR,
                    "instructor_approved": True,
                }
            )

            if created:
                instructor.set_password("TestPass123!")
                instructor.save()

            instructors.append(instructor)

        self.stdout.write(
            self.style.SUCCESS("Instructors created.")
        )

        # --------------------------------------------------
        # 3. CREATE STUDENTS
        # --------------------------------------------------

        students = []

        for i in range(1, 21):

            username = f"demo_student_{i:02d}"

            student, created = User.objects.get_or_create(
                username=username,
                defaults={
                    "email": f"{username}@example.com",
                    "first_name": f"Student{i}",
                    "last_name": "Demo",
                    "role": User.Role.STUDENT,
                }
            )

            if created:
                student.set_password("TestPass123!")
                student.save()

            students.append(student)

        self.stdout.write(
            self.style.SUCCESS("Students created.")
        )

        # --------------------------------------------------
        # 4. COURSE DATA
        # --------------------------------------------------

        course_data = [

            # Programming
            ("Python for Beginners", "programming", "beginner", "published"),
            ("Advanced Python Programming", "programming", "advanced", "published"),
            ("Java Programming Fundamentals", "programming", "beginner", "published"),
            ("C Programming Essentials", "programming", "beginner", "published"),
            ("Object Oriented Programming", "programming", "intermediate", "published"),

            # Web Development
            ("HTML and CSS Fundamentals", "web-development", "beginner", "published"),
            ("JavaScript Essentials", "web-development", "beginner", "published"),
            ("Django Web Development", "web-development", "intermediate", "published"),
            ("Building REST APIs with FastAPI", "web-development", "intermediate", "published"),
            ("Advanced Backend Development", "web-development", "advanced", "published"),

            # Database Management
            ("PostgreSQL Fundamentals", "database-management", "beginner", "published"),
            ("Advanced SQL Queries", "database-management", "intermediate", "published"),
            ("Database Design and Normalization", "database-management", "intermediate", "published"),
            ("Database Administration", "database-management", "advanced", "published"),
            ("Introduction to MongoDB", "database-management", "beginner", "published"),

            # Data Science
            ("Introduction to Data Science", "data-science", "beginner", "published"),
            ("Python for Data Analysis", "data-science", "intermediate", "published"),
            ("Machine Learning Fundamentals", "data-science", "intermediate", "published"),
            ("Data Visualization", "data-science", "beginner", "published"),

            # Cybersecurity
            ("Cybersecurity Fundamentals", "cybersecurity", "beginner", "published"),
            ("Network Security", "cybersecurity", "intermediate", "published"),

            # Cloud Computing
            ("Docker for Developers", "cloud-computing", "beginner", "published"),
            ("Introduction to Cloud Computing", "cloud-computing", "beginner", "published"),
            ("Cloud Infrastructure and Deployment", "cloud-computing", "advanced", "published"),

            # Draft courses
            ("Advanced Django Projects", "web-development", "advanced", "draft"),
            ("Python Automation", "programming", "intermediate", "draft"),
            ("Advanced PostgreSQL Administration", "database-management", "advanced", "draft"),
            ("Deep Learning Fundamentals", "data-science", "advanced", "draft"),
            ("Ethical Hacking Introduction", "cybersecurity", "beginner", "draft"),
            ("Kubernetes for Developers", "cloud-computing", "advanced", "draft"),
        ]

        courses = []

        for index, (title, category_slug, level, status) in enumerate(
            course_data, start=1
        ):

            instructor = instructors[(index - 1) % len(instructors)]

            course, created = Course.objects.update_or_create(
                slug=f"demo-course-{index:02d}",
                defaults={
                    "title": title,
                    "description": (
                        f"This course introduces you to {title}. "
                        "Learn important concepts through practical "
                        "examples, structured lessons and exercises."
                    ),
                    "instructor": instructor,
                    "category": categories[category_slug],
                    "level": level,
                    "status": status,
                    "published_at": (
                        timezone.now()
                        if status == Course.Status.PUBLISHED
                        else None
                    ),
                }
            )

            courses.append(course)

        self.stdout.write(
            self.style.SUCCESS("Courses created.")
        )

        # --------------------------------------------------
        # 5. CREATE SECTIONS AND LESSONS
        # --------------------------------------------------

        section_names = [
            "Introduction and Fundamentals",
            "Core Concepts and Practical Examples",
            "Advanced Topics and Projects",
        ]

        lesson_names = [
            "Introduction",
            "Understanding the Basics",
            "Practical Demonstration",
        ]

        for course in courses:

            for section_order, section_title in enumerate(
                section_names, start=1
            ):

                section, created = Section.objects.update_or_create(
                    course=course,
                    order=section_order,
                    defaults={
                        "title": section_title,
                        "description": (
                            f"Learn about {section_title.lower()} "
                            f"in {course.title}."
                        ),
                    }
                )

                for lesson_order, lesson_title in enumerate(
                    lesson_names, start=1
                ):

                    Lesson.objects.update_or_create(
                        section=section,
                        order=lesson_order,
                        defaults={
                            "title": (
                                f"{lesson_order}. {lesson_title}"
                            ),
                            "content": (
                                f"This lesson covers {lesson_title.lower()} "
                                f"for {course.title}. "
                                "Study the concepts and practice "
                                "what you have learned."
                            ),
                            "duration": 15 + (lesson_order * 5),
                            "is_preview": (
                                lesson_order == 1
                            ),
                        }
                    )

        self.stdout.write(
            self.style.SUCCESS("Sections and lessons created.")
        )

        # --------------------------------------------------
        # 6. CREATE ENROLLMENTS
        # --------------------------------------------------

        published_courses = [
            course for course in courses
            if course.status == Course.Status.PUBLISHED
        ]

        enrollment_count = 0

        # First 17 students receive enrollments.
        # Last 3 students remain without enrollments.

        for student_index, student in enumerate(students[:17]):

            # Give each student three different courses.
            for course_offset in range(3):

                course_index = (
                    student_index * 3 + course_offset
                ) % len(published_courses)

                course = published_courses[course_index]

                enrollment, created = Enrollment.objects.get_or_create(
                    student=student,
                    course=course,
                )

                if created:
                    enrollment_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Created {enrollment_count} new enrollments."
            )
        )

        # --------------------------------------------------
        # 7. FINAL SUMMARY
        # --------------------------------------------------

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                "Sample data population completed successfully!"
            )
        )

        self.stdout.write(f"Categories: {Category.objects.count()}")
        self.stdout.write(
            f"Instructors: {User.objects.filter(role=User.Role.INSTRUCTOR).count()}"
        )
        self.stdout.write(
            f"Students: {User.objects.filter(role=User.Role.STUDENT).count()}"
        )
        self.stdout.write(f"Courses: {Course.objects.count()}")
        self.stdout.write(f"Sections: {Section.objects.count()}")
        self.stdout.write(f"Lessons: {Lesson.objects.count()}")
        self.stdout.write(f"Enrollments: {Enrollment.objects.count()}")

