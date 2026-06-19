from django.db import models
from django.contrib import admin

class Council(models.Model):
    name = models.CharField(max_length=100)

    contact = models.CharField(max_length=100)
    contact_email = models.EmailField()

    slug = models.SlugField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} Council"


class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    budget = models.IntegerField()

    council = models.ForeignKey(Council, on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title}"


class NewsItem(models.Model):
    title = models.CharField(max_length=200)
    summary = models.TextField()
    published_at = models.DateField()
    project = models.ForeignKey(
        "Project",  # avoid circular references while keeping FK explicit
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="news_items",
    )

    class Meta:
        ordering = ["-published_at"]

    def __str__(self):
        return self.title

class NewsItemAdmin(admin.ModelAdmin):
    list_display = ("title", "published_at", "project")
    list_filter = ("published_at", "project")
    search_fields = ("title", "summary")

admin.site.register(NewsItem, NewsItemAdmin)
