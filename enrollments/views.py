from django.shortcuts import render ,redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Enrollment
from courses.models import Course

# Create your views here.


@login_required
def student_enrollments(request):
    user = request.user
    # Allow only students
    
    if request.user.role != user.Role.STUDENT:
        raise PermissionDenied
    

   # Get the student's enrollments
    enrollments =  Enrollment.objects.filter(
        student = user,
        ).select_related("course",
                         "course__instructor",
                         "course__category")

    recent_enrollments = enrollments[:5]

    context = {
        "enrollments":enrollments,
        "recent_enrollments":recent_enrollments,
        "total_enrollments":enrollments.count(),
    }

    return render(request,"enrollments/student_enrollment.html",context)


@login_required
@require_POST
def enroll_course(request, slug):

    user = request.user

    # Only students can enroll
    if user.role != user.Role.STUDENT:
        raise PermissionDenied

    # Retrieve only published courses
    course = get_object_or_404(
        Course,
        slug=slug,
        status=Course.Status.PUBLISHED
    )

    # Create enrollment if it doesn't already exist
    enrollment, created = Enrollment.objects.get_or_create(
        student=user,
        course=course
    )

    if created:
        messages.success(
        request,
        f"You have successfully enrolled in {course.title}."
    )
    else:
        messages.info(
        request,
        "You are already enrolled in this course."
    )

    return redirect("student_enrollments")