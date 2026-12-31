from django import forms
from .models import Course, Section, Lesson

class CourseForms(forms.ModelForm):

    class Meta:
        model = Course

        fields = [
            'title',
            'description',
            'category',
            'thumbnail',
            'level',
        ]

        widgets = {
            'title': forms.TextInput(
                attrs={'class':'form-control'}
            ),
            'description':forms.Textarea(
                attrs={'class':'form-control','rows':5}
            ),
            'category':forms.Select(
                attrs={'class':'form-control'}
            ),
            'thumbnail':forms.ClearableFileInput(
                attrs={'class':'form-control'}
            ),
            'level':forms.Select(
                attrs={'class':'form-control'}
            ),

        }

class SectionForm(forms.ModelForm):

    class Meta:
        model = Section
        fields = [
            'title',
            'description',
            #'order',
        ]


class LessonForm(forms.ModelForm):

    class Meta:
        model = Lesson
        fields = [
            'title',
            'content',
            'video_url',
            'attachment',
            'duration',
            #'order',
            'is_preview',
        ]
