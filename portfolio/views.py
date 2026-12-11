from django.contrib.staticfiles import finders
from django.shortcuts import get_object_or_404, render

from .models import Project
from .project_media import PROJECT_GALLERIES, TRAILER_FILE, TRAILER_PREVIEW


def home(request):
    headshot = next(
        (path for extension in ("webp", "jpg", "jpeg", "png", "avif")
         if finders.find(path := f"images/andrew-depwe-headshot.{extension}")),
        None,
    )
    return render(request, "portfolio/home.html", {"headshot": headshot})


def projects(request):
    published = Project.objects.filter(is_published=True)
    return render(request, "portfolio/projects.html", {"projects": published})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug, is_published=True)
    sections = (
        ("Business problem", project.business_problem),
        ("Tools used", project.tools_used),
        ("Key features", project.key_features),
        ("My contribution", project.contribution),
        ("Biggest challenge", project.biggest_challenge),
        ("Lessons learned", project.lessons_learned),
    )
    gallery = [
        (path, alt_text)
        for path, alt_text in PROJECT_GALLERIES.get(project.slug, ())
        if finders.find(path)
    ]
    context = {
        "project": project,
        "sections": [(heading, content) for heading, content in sections if content.strip()],
        "gallery": gallery,
    }
    if project.slug == "ai-movie-trailer":
        context.update(trailer_preview=TRAILER_PREVIEW, trailer_file=TRAILER_FILE)
    return render(request, "portfolio/project_detail.html", context)


def resume(request):
    path = "files/andrew-depwe-resume.pdf"
    return render(request, "portfolio/resume.html", {"resume_pdf": path if finders.find(path) else None})
