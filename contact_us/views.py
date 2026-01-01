from django.shortcuts import render, redirect
from django.views.generic.base import View
from django.views.generic import ListView
from .models import ContactUsProject, ProfileUser
from django.views.generic.edit import CreateView
from .forms import ContactUsForm
from django.urls import reverse_lazy


# Create your views here.

class ContactUsView(CreateView):
    template_name = 'contact_page/contact_us_page.html'
    form_class = ContactUsForm
    success_url = reverse_lazy('contact_us_page')  # بعد از ارسال فرم، خود صفحه دوباره لود می‌شود

    def form_valid(self, form):
        response = super().form_valid(form)
        self.extra_context = {'success': True}  # برای نمایش پیام موفقیت
        return response

# def store_file(file):
#     with open('temp/image.jpg', "wb+") as dest:
#         for chunk in file.chunks():
#             dest.write(chunk)


# class CreateProfile(CreateView):
#     template_name = 'contact_page/create_profile.html'
#     model = ProfileUser
#     fields = '__all__'
#     success_url = '/contact/create_profile'
