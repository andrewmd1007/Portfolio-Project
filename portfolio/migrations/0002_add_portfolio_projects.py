from django.db import migrations


PROJECTS = (
    {
        "slug": "n8n-handyman-workflow",
        "title": "n8n Agent Workflow — Handyman Service",
        "category": "Automation",
        "summary": "A handyman-service workflow that organizes customer intake, estimate preparation, appointment scheduling, and customer communication, with human review steps.",
        "business_problem": "The workflow organizes service requests from intake through customer confirmation, with people reviewing the request and estimate before it moves forward.",
        "tools_used": "n8n, OpenAI, Google Sheets, Gmail",
        "key_features": "A Google Sheets trigger starts intake. After a human review, the pricing agent calculates a quote. A second human review precedes scheduling and schedule validation. The communication agent sends the confirmation email. This page presents the workflow as a static case study.",
        "display_order": 1,
        "is_published": True,
    },
    {
        "slug": "langchain-job-search",
        "title": "LangChain Agent — Job Search",
        "category": "AI agent",
        "summary": "A conversational job-search assistant that accepts role and location preferences, searches matching U.S. job postings, and presents results in a table with a CSV download option.",
        "business_problem": "The assistant helps users narrow a job search and organize the results for review.",
        "tools_used": "LangChain",
        "key_features": "Users can enter a role and location and specify salary, experience level, employment type, posting recency, and remote-only preferences. For example, a user can ask for project management roles in Austin, Texas. The table and CSV present example results.",
        "display_order": 2,
        "is_published": True,
    },
    {
        "slug": "scikit-learn-video-game-ratings",
        "title": "Machine Learning Project — scikit-learn",
        "category": "Machine learning",
        "summary": "A scikit-learn project that predicts video-game ratings from training data.",
        "business_problem": "The project explores how training data can be used to predict video-game ratings.",
        "tools_used": "Python, scikit-learn",
        "display_order": 3,
        "is_published": True,
    },
    {
        "slug": "learning-log",
        "title": "Learning Log — Django",
        "category": "Web development",
        "summary": "A Django learning-log web app for organizing topics and their learning entries.",
        "business_problem": "The app gives learners a place to group notes and observations by topic.",
        "tools_used": "Django, Render",
        "key_features": "Organize learning entries under their related topics.",
        "demo_url": "https://learninglogproject-2.onrender.com/",
        "display_order": 4,
        "is_published": True,
    },
    {
        "slug": "pickleball-tournament-platform",
        "title": "Pickleball Tournament Platform — Django",
        "category": "Web development",
        "summary": "A Django platform for managing pickleball tournaments.",
        "business_problem": "The platform provides a central place to manage pickleball tournaments.",
        "tools_used": "Django, Render",
        "demo_url": "https://pickleball-pilot.onrender.com/",
        "display_order": 5,
        "is_published": True,
    },
    {
        "slug": "ai-movie-trailer",
        "title": "AI-Created Movie Trailer",
        "category": "Creative AI",
        "summary": "An AI-created movie trailer.",
        "business_problem": "This project explores the use of AI in creating a movie trailer.",
        "display_order": 6,
        "is_published": True,
    },
    {
        "slug": "chatbase-ai-assistant",
        "title": "Chatbase AI Assistant — Portfolio Integration",
        "category": "AI agent",
        "summary": "A resume-based Chatbase assistant named Andy that lets portfolio visitors ask questions about Andrew.",
        "business_problem": "Visitors can ask questions about Andrew’s background and projects as they browse the portfolio.",
        "tools_used": "Chatbase, Django templates",
        "key_features": "Chatbase hosts Andy, and its widget loads through the shared Django layout. The assistant is set up to answer in a friendly, helpful tone using Andrew’s resume and supplied project information, and to say when it does not know an answer.",
        "display_order": 7,
        "is_published": True,
    },
)


def add_portfolio_projects(apps, schema_editor):
    project_model = apps.get_model("portfolio", "Project")
    projects = project_model.objects.using(schema_editor.connection.alias)
    for project in PROJECTS:
        defaults = project.copy()
        slug = defaults.pop("slug")
        projects.get_or_create(slug=slug, defaults=defaults)


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0001_initial")]
    operations = [migrations.RunPython(add_portfolio_projects, migrations.RunPython.noop)]
