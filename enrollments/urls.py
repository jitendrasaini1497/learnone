from django.urls import path
from . import views

urlpatterns = [
    path("my_enrollments",views.student_enrollments,name="student_enrollments"),
    path("enroll/<slug:slug>/",views.enroll_course,name="enroll"),

]