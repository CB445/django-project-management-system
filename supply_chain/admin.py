from django.contrib import admin
from .models import Ward, Councillor, CouncilProject, NewsItem

@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)

@admin.register(Councillor)
class CouncillorAdmin(admin.ModelAdmin):
    list_display = ("name", "ward", "email", "phone")
    list_filter = ("ward",)
    search_fields = ("name", "email")

@admin.register(CouncilProject)
class CouncilProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "ward", "councillor", "start_date", "end_date", "budget")
    list_filter = ("status", "ward", "councillor")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("-created_at",)
    date_hierarchy = "created_at"

@admin.register(NewsItem)
class NewsItemAdmin(admin.ModelAdmin):
    list_display = ("title", "published_at", "project")
    list_filter = ("published_at",)
    search_fields = ("title", "summary")
    date_hierarchy = "published_at"
    ordering = ("-published_at",)
