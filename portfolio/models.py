from django.db import models


class Project(models.Model):
    title = models.CharField(max_length=160)
    slug = models.SlugField(max_length=160, unique=True)
    summary = models.CharField(max_length=280)
    business_problem = models.TextField(blank=True)
    tools_used = models.TextField(blank=True)
    key_features = models.TextField(blank=True)
    contribution = models.TextField(blank=True)
    biggest_challenge = models.TextField(blank=True)
    lessons_learned = models.TextField(blank=True)
    category = models.CharField(max_length=80, blank=True)
    image_url = models.URLField(max_length=500, blank=True)
    github_url = models.URLField(max_length=500, blank=True)
    demo_url = models.URLField(max_length=500, blank=True)
    is_published = models.BooleanField(default=False)
    display_order = models.IntegerField(default=0, help_text="Lower numbers appear first.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("display_order", "pk")

    def __str__(self):
        return self.title
