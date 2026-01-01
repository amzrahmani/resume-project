from django.contrib import admin
from . import models


# Register your models here.
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("name",)


class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "is_active",
        "created_at",
    )
    list_filter = ("category", "is_active")
    search_fields = ("title", "short_description", "tech_stack")
    list_select_related = ("category",)
    list_per_page = 20

    fieldsets = (
        ("اطلاعات اصلی", {
            "fields": ("title", "short_description", "category")
        }),
        ("جزئیات فنی", {
            "fields": ("tech_stack",)
        }),
        ("لینک‌ها", {
            "fields": ("github_url", "live_demo_url")
        }),
        ("رسانه", {
            "fields": ("image",)
        }),
        ("وضعیت", {
            "fields": ("is_active",)
        }),
    )


admin.site.register(models.Category, CategoryAdmin)
admin.site.register(models.Project, ProjectAdmin)
