from django.urls import path
from . import views

from django.urls import path, include

urlpatterns = [
    path('resume/',views.ResumeView.as_view(),name = 'resume'),
]

