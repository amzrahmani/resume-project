from django.urls import path
from . import views

urlpatterns = [
    path('works/', views.WorkViews.as_view(), name='works_page'),
    path('<str:slug>/', views.ProjectDetailView.as_view(), name='project_detail'),

]
