from django.urls import path
from django.views.generic import TemplateView

from . import views

app_name = "portfolio"
urlpatterns = [
    path("", views.home, name="home"),
    path("about/", TemplateView.as_view(template_name="portfolio/about.html"), name="about"),
    path("projects/", views.projects, name="projects"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),
    path("skills/", TemplateView.as_view(template_name="portfolio/skills.html"), name="skills"),
    path("resume/", views.resume, name="resume"),
    path("contact/", TemplateView.as_view(template_name="portfolio/contact.html"), name="contact"),
]
