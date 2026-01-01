from django.shortcuts import render
from .models import Skill, Education, Experience
# Create your views here.
from django.views.generic import TemplateView
from django.views.generic.base import View

from django.views.generic import TemplateView
from .models import Education, Experience, Skill


class ResumeView(TemplateView):
    template_name = 'resume/resume.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['educations'] = Education.objects.all()
        context['experiences'] = Experience.objects.all()
        context['skills'] = Skill.objects.all()
        return context
