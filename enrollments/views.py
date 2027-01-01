from django.shortcuts import render ,redirect
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from .models import Enrollment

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
