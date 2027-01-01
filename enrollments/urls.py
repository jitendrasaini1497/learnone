from django.urls import path
from . import views

urlpatterns = [
    path("my_enrollments",views.student_enrollments,name="student_enrollments"),

]