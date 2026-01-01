from django.shortcuts import render
from django.views.generic import TemplateView
from resume.models import Education, Experience, Skill
from .models import Project


class HomeView(TemplateView):
    template_name = 'home_module/index_page.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['educations'] = Education.objects.all()
        context['experiences'] = Experience.objects.all()
        context['skills'] = Skill.objects.all()
        context['projects'] = Project.objects.filter(is_active=True)
        return context


def site_header_component(request):
    return render(request, 'shared/site_header_component.html')


def site_footer_component(request):
    return render(request, 'shared/site_footer_component.html')


def aside_component(request):
    return render(request, 'shared/aside_component.html')
