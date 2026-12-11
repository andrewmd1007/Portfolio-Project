# Andrew Depwe’s portfolio

A Django portfolio for the AI course mock interview. Running the migrations adds the seven supplied portfolio projects when their slugs are absent. You can update the entries in Django Admin.

## Run locally in Windows PowerShell

Use Python 3.13 and run these commands from the project directory.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/ for the portfolio and http://127.0.0.1:8000/admin/ for Django Admin. Add each case study under **Projects**. The slug becomes the last part of the URL. Lower **Display order** values appear first. Select **Is published** when the project is ready for visitors.

Edit the About and Skills content in `portfolio/templates/portfolio/`. Put the original headshot in `static/images/andrew-depwe-headshot.webp` or use its actual image extension. The Home page detects WebP, JPG, JPEG, PNG, and AVIF. Put the resume PDF in `static/files/andrew-depwe-resume.pdf`. The Resume page offers an email request if the PDF is missing.

## Push to GitHub

Create an empty GitHub repository with your chosen visibility. This workspace uses the `main` branch. From this workspace, run the following in PowerShell using your new repository URL.

```powershell
git remote add origin https://github.com/YOUR-ACCOUNT/YOUR-REPO.git
git push -u origin main
```

## Deploy to Render

1. Create a Render Web Service from the GitHub repository and choose the Python runtime.
2. Generate a unique `SECRET_KEY` in Render and set `PYTHON_VERSION` to a supported Python 3.13 patch release. Leave `DATABASE_URL` unset to use SQLite. Render supplies `RENDER` and `RENDER_EXTERNAL_HOSTNAME`, which the app uses to disable debug mode and configure the allowed host and HTTPS origin.
3. Set the build command to `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`. The migrations create the SQLite database during the build and add all seven projects.
4. Set the start command to `gunicorn config.wsgi:application` and deploy.
5. Check the deployment logs and open the public URL. Verify the project gallery images, Google Drive trailer playback, and the Chatbase bubble.

[Render’s Django deployment guide](https://render.com/docs/deploy-django)

SQLite changes made on Render, including Django Admin edits and new accounts, can be lost on restart, spin-down, or redeploy. The public projects come from the build and require no admin account. For durable admin changes, set `DATABASE_URL` to a Render PostgreSQL internal URL in the same region as the web service. If the service includes Render Shell, create an admin with `python manage.py createsuperuser`. [Render’s free instance limits](https://render.com/docs/free)

## Project media

The handyman and job-search galleries use the filenames in `portfolio/project_media.py` relative to `static/`. Keep those project slugs when editing the records. Add only public display copies. Keep the original handyman screenshots outside the repository’s static directory, and obscure names, email addresses, phone numbers, and street addresses in the public copies.

The movie trailer is embedded from Google Drive. Set its sharing access to **Anyone with the link** so visitors can play it. Andy, the resume-based Chatbase assistant, loads through the shared template include at `portfolio/templates/portfolio/includes/chatbase.html`.
