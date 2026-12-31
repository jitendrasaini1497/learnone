from django.urls import path
from .  import views

urlpatterns = [

    path('create/',views.course_create,name='course_create'),
    path('my-courses/',views.instructor_course_list,name='instructor_course'),
    path('my-courses/<slug:slug>/',views.instructor_course_details,name='instructor_course_detail'),
    path('my-courses/<slug:slug>/builder/', views.course_builder, name='course_builder'),
    path('my-courses/<slug:slug>/manage/',views.manage_course,name='manage_course'
),

]