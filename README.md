# student_mgmt — Student Management System

A beginner-friendly Django + SQLite student management application with a responsive Bootstrap interface.

## Features

- Student model: name, unique roll number, unique email, department, CGPA (0.00–4.00), and automatically recorded creation date.
- List all student records.
- Search by student name, roll number, or email.
- Filter by department.
- Create and edit student records with server-side validation.
- Delete records using a separate confirmation page and POST request with CSRF protection.
- Django admin integration.
- SQLite database; no separate database server required.
- Bootstrap 5 responsive layout with custom CSS.

## Requirements

- Python 3.10+
- pip

## Setup and run

Open a terminal in the extracted `student_mgmt` project directory.

### 1. Create a virtual environment (recommended)

**Windows PowerShell**
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Django

```bash
pip install -r requirements.txt
```

### 3. Create database tables

```bash
python manage.py makemigrations students
python manage.py migrate
```

### 4. Create an admin superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to set a username, email (optional), and password.

### 5. Start the development server

```bash
python manage.py runserver
```

Open the app at **http://127.0.0.1:8000/**.

Django admin is available at **http://127.0.0.1:8000/admin/**. Sign in with the superuser credentials created above.

## Project structure

```text
student_mgmt/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── student_mgmt/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── students/
│   ├── migrations/
│   │   └── __init__.py
│   ├── templates/
│   │   └── students/
│   │       ├── base.html
│   │       ├── student_list.html
│   │       ├── student_form.html
│   │       └── student_confirm_delete.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
└── static/
    └── css/
        └── style.css
```

## Data model

| Field | Type | Notes |
|---|---|---|
| name | CharField | Required, up to 120 characters |
| roll_number | CharField | Required and unique |
| email | EmailField | Required and unique |
| department | CharField | Required |
| cgpa | DecimalField | Required, from 0.00 to 4.00 |
| created_at | DateTimeField | Automatically set on creation |

## Notes

- The SQLite file `db.sqlite3` is generated when migrations are applied and is intentionally excluded from Git using `.gitignore`.
- Bootstrap is loaded from jsDelivr CDN, so an internet connection is needed for Bootstrap styling.
- `DEBUG=True` and the development secret key are for local development only. Before deployment, set a secure secret key, configure `ALLOWED_HOSTS`, disable debug mode, and use a production-ready WSGI/ASGI server.
