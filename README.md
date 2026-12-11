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

1. Create a Render PostgreSQL database and copy its internal connection URL.
2. Create a Render Web Service from the GitHub repository. Choose the Python runtime and place the service in the same region as the database.
3. Set `DATABASE_URL` to the database’s internal connection URL and generate a unique `SECRET_KEY` in Render. Set `PYTHON_VERSION` to a supported Python 3.13 patch release. Render supplies `RENDER` and `RENDER_EXTERNAL_HOSTNAME`. The app uses these values to disable debug mode and configure the allowed host and HTTPS origin.
4. Set the build command to `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`.
5. Set the start command to `gunicorn config.wsgi:application` and deploy.
6. Check the deployment logs and open the public URL. Verify the project gallery images, Google Drive trailer playback, and the Chatbase bubble. The build command adds the seven projects through Django migrations.
7. If your service includes Render Shell, run `python manage.py createsuperuser` there and sign in at `/admin/`. Enter your password privately at the prompt.

[Render’s Django deployment guide](https://render.com/docs/deploy-django)

Free web services can spin down while idle and lack Shell access. Free PostgreSQL databases expire after 30 days. The seven public projects are available after the build, even before an admin account exists. [Render’s free instance limits](https://render.com/docs/free)

## Project media

The handyman and job-search galleries use the filenames in `portfolio/project_media.py` relative to `static/`. Keep those project slugs when editing the records. Add only public display copies. Keep the original handyman screenshots outside the repository’s static directory, and obscure names, email addresses, phone numbers, and street addresses in the public copies.

The movie trailer is embedded from Google Drive. Set its sharing access to **Anyone with the link** so visitors can play it. Andy, the resume-based Chatbase assistant, loads through the shared template include at `portfolio/templates/portfolio/includes/chatbase.html`.
