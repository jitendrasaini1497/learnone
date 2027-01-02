from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.utils.text import slugify
from django.urls import reverse
from django.views.decorators.http import require_POST

from accounts.models import User
from enrollments.models import Enrollment
from .models import Course,Section,Lesson,Category
from .forms import CourseForms,SectionForm,LessonForm
from django.db.models import Q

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

    section_form = SectionForm()
    lesson_form = LessonForm()

    # Handle form submissions
    if request.method == 'POST':

        action = request.POST.get('action')

        # Create a section
        if action == 'add_section':

            section_form = SectionForm(request.POST)

            if section_form.is_valid():

                section = section_form.save(commit=False)
                section.course = course
                # Automatically assign the next section order
                last_section = course.sections.order_by('-order').first()

                section.order = (
                    last_section.order + 1
                    if last_section
                    else 1
                )
                
                section.save()

                messages.success(
                    request,
                    'Section created successfully!'
                )

                return redirect(
                    f'{request.path}?section={section.id}'
                )

        # Create a lesson
        elif action == 'add_lesson':

            section_id = request.POST.get('section_id')

            section = get_object_or_404(
                Section,
                id=section_id,
                course=course
            )

            lesson_form = LessonForm(
                request.POST,
                request.FILES
            )

            if lesson_form.is_valid():

                lesson = lesson_form.save(commit=False)
                lesson.section = section
                last_lesson = section.lessons.order_by('-order').first()
                 
                lesson.order = (
                                     last_lesson.order + 1
                                     if last_lesson
                                     else 1
                                 )   


                lesson.save()

                messages.success(
                    request,
                    'Lesson created successfully! You can add another.'
                )

                return redirect(
                    f'{request.path}?section={section.id}'
                )

    # Retrieve course sections and their lessons
    sections = course.sections.prefetch_related(
        'lessons'
    ).all()

    selected_section = None
    selected_lesson = None

    section_id = (
        request.POST.get('section_id')
        if request.method == 'POST'
        and request.POST.get('action') == 'add_lesson'
        else request.GET.get('section')
        )
    lesson_id = request.GET.get('lesson')

    # Retrieve selected section
    if section_id:
        selected_section = get_object_or_404(
            Section,
            id=section_id,
            course=course
        )

    elif sections.exists():
        selected_section = sections.first()

    # Retrieve selected lesson
    if lesson_id and selected_section:

        selected_lesson = get_object_or_404(
            Lesson,
            id=lesson_id,
            section=selected_section
        )

    return render(
        request,
        'courses/course_builder.html',
        {
            'course': course,
            'sections': sections,
            'selected_section': selected_section,
            'selected_lesson': selected_lesson,
            'section_form': section_form,
            'lesson_form': lesson_form,
        }
    )


@login_required
def manage_course(request, slug):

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

    # Default selection
    selected_type = request.GET.get('type', 'course')
    section_id = request.GET.get('section')
    lesson_id = request.GET.get('lesson')

    selected_section = None
    selected_lesson = None

    course_form = CourseForms(instance=course)
    section_form = None
    lesson_form = None

    # Handle updates
    if request.method == 'POST':

        action = request.POST.get('action')

        # Update course
        if action == 'update_course':

            course_form = CourseForms(
                request.POST,
                request.FILES,
                instance=course
            )

            selected_type = 'course'

            if course_form.is_valid():

                course_form.save()

                messages.success(
                    request,
                    'Course updated successfully!'
                )

                return redirect(
                    f'{request.path}?type=course'
                )

        # Update section
        elif action == 'update_section':

            section = get_object_or_404(
                Section,
                id=request.POST.get('section_id'),
                course=course
            )

            selected_section = section
            selected_type = 'section'
            section_id = section.id

            section_form = SectionForm(
                request.POST,
                instance=section
            )

            if section_form.is_valid():

                section_form.save()

                messages.success(
                    request,
                    'Section updated successfully!'
                )

                return redirect(
                    f'{request.path}?type=section&section={section.id}'
                )

        # Update lesson
        elif action == 'update_lesson':

            lesson = get_object_or_404(
                Lesson,
                id=request.POST.get('lesson_id'),
                section__course=course
            )

            selected_section = lesson.section
            selected_lesson = lesson
            selected_type = 'lesson'
            section_id = lesson.section.id
            lesson_id = lesson.id

            lesson_form = LessonForm(
                request.POST,
                request.FILES,
                instance=lesson
            )

            if lesson_form.is_valid():

                lesson_form.save()

                messages.success(
                    request,
                    'Lesson updated successfully!'
                )

                return redirect(
                    f'{request.path}?type=lesson&section={lesson.section.id}&lesson={lesson.id}'
                )

    # Retrieve course structure
    sections = course.sections.prefetch_related(
        'lessons'
    ).all()

    # Retrieve selected section
    if section_id:

        selected_section = get_object_or_404(
            Section,
            id=section_id,
            course=course
        )

    # Retrieve selected lesson
    if lesson_id:

        selected_lesson = get_object_or_404(
            Lesson,
            id=lesson_id,
            section__course=course
        )

        selected_section = selected_lesson.section

    # Prepare forms for GET requests
    if request.method == 'GET':

        if selected_type == 'section' and selected_section:

            section_form = SectionForm(
                instance=selected_section
            )

        elif selected_type == 'lesson' and selected_lesson:

            lesson_form = LessonForm(
                instance=selected_lesson
            )

    return render(
        request,
        'courses/manage_course.html',
        {
            'course': course,
            'sections': sections,
            'selected_type': selected_type,
            'selected_section': selected_section,
            'selected_lesson': selected_lesson,
            'course_form': course_form,
            'section_form': section_form,
            'lesson_form': lesson_form,
        }
    )


@login_required
def course_list(request):

    courses = Course.objects.filter(
        status="published"
    ).select_related(
        "instructor",
        "category"
    )

    # Search
    search_query = request.GET.get("q", "")

    if search_query:
        courses = courses.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    # Category filter
    category_id = request.GET.get("category")

    if category_id:
        courses = courses.filter(
            category_id=category_id
        )

    # Level filter
    level = request.GET.get("level")

    if level:
        courses = courses.filter(
            level=level
        )

    context = {
        "courses": courses,
        "categories": Category.objects.all(),
        "search_query": search_query,
        "selected_category": category_id,
        "selected_level": level,
    }

    return render(
        request,
        "courses/course_list.html",
        context
    )

@login_required
def course_detail(request, slug):

    course = get_object_or_404(
        Course.objects.select_related(
            "instructor",
            "category"
        ).prefetch_related(
            "sections__lessons"
        ),
        slug=slug,
        status=Course.Status.PUBLISHED
    )


    is_enrolled = False

    if request.user.is_authenticated:
        if request.user.role == request.user.Role.STUDENT:

            is_enrolled = Enrollment.objects.filter(
                student=request.user,
                course=course
            ).exists()

    context = {
        "course": course,
        "is_enrolled": is_enrolled,
    }

   

    return render(
        request,
        "courses/course_details.html",
        context
    )





@login_required
@require_POST
def delete_course(request,slug):

    if (request.user.role != User.Role.INSTRUCTOR
        or not request.user.instructor_approved):
        
        raise PermissionDenied
        

    course = get_object_or_404(
        Course ,
        slug = slug,
        instructor=request.user

    )

    course_title = course.title

    course.delete()

    messages.success(request,
                     f'"{course_title}" was deleted successfully.')

    return redirect('instructor_course')


@login_required
@require_POST
def delete_section(request,slug,section_id):

    if (request.user.role != User.Role.INSTRUCTOR
            or not request.user.instructor_approved):
            
            raise PermissionDenied
            
    
    course = get_object_or_404(
            Course ,
            slug = slug,
            instructor=request.user
    
    )

    section = get_object_or_404( 
        Section,
        id=section_id,
        course=course
        
        )

    section_title = section.title

    section.delete()

    messages.success(request,
                     f'"{section_title}" and its lesson were deleted.')

    return redirect(
        f"{reverse('manage_course', kwargs={'slug': course.slug})}?type=course"
    )


@login_required
@require_POST
def delete_lesson(request, slug, lesson_id):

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

    lesson = get_object_or_404(
        Lesson,
        id=lesson_id,
        section__course=course
    )

    section_id = lesson.section.id
    lesson_title = lesson.title

    lesson.delete()

    messages.success(
        request,
        f'Lesson "{lesson_title}" was deleted successfully.'
    )

    return redirect(
        f"{reverse('manage_course', kwargs={'slug': course.slug})}?type=section&section={section_id}"
    )

