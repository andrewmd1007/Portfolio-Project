from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "display_order", "is_published", "updated_at")
    list_filter = ("is_published", "category")
    search_fields = ("title",)
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("display_order", "pk")
