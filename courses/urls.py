from django.urls import path
from .  import views

urlpatterns = [

    path('create/',views.course_create,name='course_create'),
    path('my-courses/',views.instructor_course_list,name='instructor_course'),
    path('my-courses/<slug:slug>/',views.instructor_course_details,name='instructor_course_detail'),
    path('my-courses/<slug:slug>/builder/', views.course_builder, name='course_builder'),
    path('my-courses/<slug:slug>/manage/',views.manage_course,name='manage_course'),
    path('my-courses/<slug:slug>/delete/',views.delete_course,name='delete_course'),
    path('my-courses/<slug:slug>/sections/<int:section_id>/delete/',views.delete_section,name='delete_section'),
    path('my-courses/<slug:slug>/lessons/<int:lesson_id>/delete/',views.delete_lesson,name='delete_lesson'),
    path("", views.course_list, name="course_list"),
    path('course-details/<slug:slug>/',views.course_detail,name="course_details"),


]