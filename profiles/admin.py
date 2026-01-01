from django.contrib import admin
from .models import Profile_module


@admin.register(Profile_module)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'job_title', 'is_active')
    list_editable = ('is_active',)
