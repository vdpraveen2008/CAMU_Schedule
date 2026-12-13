# Ex 08 — CAMU Schedule with Django and Bootstrap

## Aim

Create a responsive CAMU class timetable using Django and Bootstrap.

## Repository steps

1. Clone this repository from GitHub.
2. Create a Django project with Django Admin enabled.
3. Create a new Django app inside the project.
4. Add the Bootstrap CDN link inside the page template's `<head>`.
5. Build the timetable with Bootstrap table classes.
6. Add a header or footer with the student's name.
7. Run the website on localhost.

## What this project includes

- Django project: `camu_schedule`
- Django app: `schedule`
- Responsive schedule page at `/`, with Django Admin at `/admin/`
- Bootstrap 5.3.9 CDN and Bootstrap table classes (`table`, `table-bordered`, `table-striped`, and `table-hover`)
- Bootstrap classes only; no custom CSS

## Run locally on Windows

From this repository folder, activate the existing virtual environment and run the app:

```powershell
..\env1\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

Edit the sample timetable in `schedule/views.py` to use your actual class times and subjects.
