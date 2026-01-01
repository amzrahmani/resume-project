from django.shortcuts import render
from django.views.generic.base import View, TemplateView


# Create your views here.
class AboutMeView(TemplateView):
    template_name = 'about_me/about_page.html'
