from django.shortcuts import render
from django.views import View
from django.views.generic.base import TemplateView
from django.views.generic import ListView, CreateView, DetailView
from .models import Project


# Create your views here.
class WorkViews(ListView):
    model = Project
    template_name = 'works/work_module.html'
    context_object_name = 'projects'

    def get_queryset(self):
        return Project.objects.filter(is_active=True).select_related('category')


class ProjectDetailView(DetailView):
    model = Project
    template_name = 'works/project_detail.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    context_object_name = 'project'
