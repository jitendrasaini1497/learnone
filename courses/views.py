from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.utils.text import slugify

from accounts.models import User
from .models import Course,Section,Lesson
from .forms import CourseForms,SectionForm,LessonForm

# Create your views here.


@login_required
def course_create(request):

    if (request.user.role  !=  User.Role.INSTRUCTOR
        or not request.user.instructor_approved):


        raise PermissionDenied

    if request.method == 'POST':
        form = CourseForms(request.POST,request.FILES)

        if form.is_valid():

            course = form.save(commit=False)
            course.instructor = request.user
            course.status = course.status.DRAFT

            base_slug = slugify(course.title) or 'course'
            base_slug = base_slug[:210]
            slug = base_slug
            counter = 1

            while Course.objects.filter(slug=slug).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1
               
            course.slug = slug
            course.save()

            messages.success(
                request,'Course created successfully!'
            )

            return redirect('dashboard')


    else:
        form = CourseForms()

    return render(
        request,
        'courses/course_create.html',
        {'form':form}
    )

@login_required
def instructor_course_list(request):


    if (request.user.role != User.Role.INSTRUCTOR
        or not request.user.instructor_approved):

        raise PermissionDenied

    courses = Course.objects.filter(
        instructor=request.user
        ).order_by('-created_at')

    return render(request,
                  'courses/instructor_courses.html',
                {'courses':courses}
            )

@login_required
def instructor_course_details(request,slug):

    if(request.user.role != User.Role.INSTRUCTOR
       or not request.user.instructor_approved):

        raise PermissionDenied

    course = get_object_or_404(
        Course,
        slug=slug,
        instructor=request.user
    )

    return render(
        request,
        'courses/instructor_courses_detail.html',
        {'course':course}
        )



@login_required
def course_builder(request, slug):

    if (
        request.user.role != User.Role.INSTRUCTOR
        or not request.user.instructor_approved
    ):
        raise PermissionDenied

    course = get_object_or_404(
        Course,
        slug=slug,
        instructor=request.user
    )

    # Handle form submissions
    if request.method == 'POST':

        action = request.POST.get('action')

        # Add a new section
        if action == 'add_section':

            form = SectionForm(request.POST)

            if form.is_valid():

                section = form.save(commit=False)
                section.course = course
                section.save()

                messages.success(
                    request,
                    'Section created successfully!'
                )

                return redirect(
                    f'{request.path}?section={section.id}'
                )

        # Add a new lesson
        elif action == 'add_lesson':

            section_id = request.POST.get('section_id')

            section = get_object_or_404(
                Section,
                id=section_id,
                course=course
            )

            form = LessonForm(
                request.POST,
                request.FILES
            )

            if form.is_valid():

                lesson = form.save(commit=False)
                lesson.section = section
                lesson.save()

                messages.success(
                    request,
                    'Lesson created successfully!'
                )

                return redirect(
                    f'{request.path}?section={section.id}'
                )

    # Retrieve sections
    sections = course.sections.prefetch_related(
        'lessons'
    ).all()

    selected_section = None

    section_id = request.GET.get('section')

    if section_id:
        selected_section = get_object_or_404(
            Section,
            id=section_id,
            course=course
        )

    elif sections.exists():
        selected_section = sections.first()

    return render(
        request,
        'courses/course_builder.html',
        {
            'course': course,
            'sections': sections,
            'selected_section': selected_section,
            'section_form': SectionForm(),
            'lesson_form': LessonForm(),
        }
    )
