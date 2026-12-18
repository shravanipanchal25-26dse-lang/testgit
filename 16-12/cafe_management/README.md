# Cafe Management System (Django)

A simple cafe menu manager with Veg / Non-Veg categories, dish CRUD, prices, search, filters and Django admin. Uses SQLite.

## 1. Requirements
- Python 3.10 or newer
- pip

## 2. Open the project folder
```bash
cd cafe_management
```

## 3. Create and activate a virtual environment

Windows PowerShell:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Windows Command Prompt:
```bat
venv\Scripts\activate
```

macOS / Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

## 4. Install Django
```bash
python -m pip install -r requirements.txt
```

## 5. Create database tables
```bash
python manage.py makemigrations menu
python manage.py migrate
```

## 6. Create admin login
```bash
python manage.py createsuperuser
```
Follow the prompts to enter username, email (optional) and password.

## 7. Run the development server
```bash
python manage.py runserver
```

Open:
- Cafe menu: http://127.0.0.1:8000/
- Django admin: http://127.0.0.1:8000/admin/

## Features
- Add, edit and delete dishes
- Veg and Non-Veg categories
- Price and description
- Available / unavailable status
- Search by dish name or description
- Filter by category and availability
- Django admin management

## Notes
- The database file `db.sqlite3` is created after migrations.
- This starter project is for local development. Before public deployment, set `DEBUG = False`, use a secure environment-based `SECRET_KEY`, configure `ALLOWED_HOSTS`, and collect static files.
