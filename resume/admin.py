from django.contrib import admin
from .models import Education, Experience, Skill


class EducationAdmin(admin.ModelAdmin):
    list_display = ('title', 'institute', 'period', 'order')
    list_editable = ('order',)


admin.site.register(Education, EducationAdmin)


class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'period', 'order')
    list_editable = ('order',)


admin.site.register(Experience, ExperienceAdmin)


class SkillAdmin(admin.ModelAdmin):
    list_display = ('title', 'percent', 'is_active')
    list_filter = ('is_active',)


admin.site.register(Skill, SkillAdmin)
