# Gym Membership Management

A Django-based gym management application for creating, listing, editing, and deleting gym members.

## Features

- Add gym members
- View all gym members
- Edit member details
- Delete members with confirmation
- Use the Django admin interface
- Bootstrap 5 responsive user interface
- Monthly, quarterly, and yearly membership choices

## Technology Stack

- Python 3.15
- Django 6.1.4
- Django REST Framework 3.18.3
- SQLite
- Bootstrap 5.3.3
- django-environ-style settings through `python-decouple`
- WhiteNoise for static files
- Gunicorn for production serving

## Member Data

The `Member` model contains:

| Field | Type | Rules |
|---|---|---|
| `id` | Big Auto Field | Primary key |
| `name` | CharField | Maximum 100 characters |
| `age` | Positive Integer | Required |
| `city` | CharField | Maximum 100 characters |
| `membership` | Choice field | `Monthly`, `Quarterly`, or `Yearly` |

## Project Structure

```text
Gym_Mgt/
|-- manage.py                  # Django command entry point
|-- gymdb                      # SQLite database file
|-- requirement.txt            # Basic package installation commands
|-- requirements.txt           # Pinned Python dependencies
|-- vercel.json                # Vercel deployment configuration
|-- Gym_Mgt/
|   |-- settings.py            # Django settings and environment variables
|   |-- urls.py                # Top-level URL configuration
|   |-- wsgi.py                # WSGI application
|   |-- asgi.py                # ASGI application
|   `-- .env                   # Local SECRET_KEY and DEBUG values
`-- members/
    |-- models.py              # Member model
    |-- forms.py               # Member ModelForm
    |-- views.py               # List, add, edit, and delete views
    |-- urls.py                # Member application routes
    |-- admin.py               # Django admin registration
    |-- tests.py               # Django tests
    |-- migrations/
    |   `-- 0001_initial.py    # Initial Member table migration
    `-- templates/members/
        |-- base.html
        |-- member_list.html
        |-- member_form.html
        `-- member_confirm_delete.html
```

## Requirements

- Windows 10 or 11
- Python 3.10 or newer
- pip
- Optional: virtual environment

The project was created with Python 3.15.2 and Django 6.1.4.

## Local Setup on Windows

Open PowerShell in the project directory that contains `manage.py`, then run:

```powershell
cd D:\Gym_Mgt\Gym_Mgt
```

### 1. Create a virtual environment

```powershell
python -m venv .venv
```

### 2. Activate the virtual environment

PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Command Prompt:

```bat
.venv\Scripts\activate.bat
```

If PowerShell blocks activation, enable scripts for the current PowerShell process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 3. Install dependencies

From the project directory:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The `requirement.txt` file contains a few individual installation commands. The preferred dependency file is `requirements.txt`.

For a manual installation:

```powershell
pip install django
pip install djangorestframework
pip install gunicorn
pip install whitenoise
pip install mysqlclient
pip install python-decouple
```

## Environment Configuration

The settings load `SECRET_KEY` and `DEBUG` with `python-decouple`.

Create or update `Gym_Mgt/.env`:

```dotenv
SECRET_KEY=replace-with-a-long-random-secret-key
DEBUG=True
```

For production:

```dotenv
SECRET_KEY=replace-with-a-secure-random-secret-key
DEBUG=False
```

Do not commit real secret keys. Generate a Django-compatible secret with:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Database Setup

The project uses SQLite:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "gymdb",
    }
}
```

Apply migrations:

```powershell
python manage.py makemigrations
python manage.py migrate
```

The migration in `members/migrations/0001_initial.py` creates the `Member` table.

To open the SQLite shell:

```powershell
python manage.py dbshell
```

Useful SQLite commands inside the shell:

```sql
.tables
.schema members_member
SELECT * FROM members_member;
.quit
```

## Create an Administrator

```powershell
python manage.py createsuperuser
```

Enter a username, optional email, and password when prompted.

## Run the Application

Start the development server:

```powershell
python manage.py runserver
```

Start on a specific host and port:

```powershell
python manage.py runserver 0.0.0.0:8000
```

Open:

- Member application: http://127.0.0.1:8000/members/
- Django admin: http://127.0.0.1:8000/admin/

## Application Routes

| URL | Name | Methods | Purpose |
|---|---|---|---|
| `/members/` | `member_list` | GET | List all members |
| `/members/add/` | `member_create` | GET, POST | Create a member |
| `/members/edit/<pk>/` | `member_update` | GET, POST | Edit a member |
| `/members/delete/<pk>/` | `member_delete` | GET, POST | Confirm and delete a member |
| `/admin/` | Django admin | GET, POST | Manage the application and users |

If no members exist, the list page displays `No gym members added yet.`

## Django Management Commands

```powershell
# Show project information
python manage.py help

# Check configuration and common project problems
python manage.py check

# Run Django tests
python manage.py test

# Run tests for the members app only
python manage.py test members

# Create migration files after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Inspect migration state
python manage.py showmigrations

# Start an interactive Django shell
python manage.py shell

# Collect static files for deployment
python manage.py collectstatic

# Start Django's development server
python manage.py runserver

# Create an admin user
python manage.py createsuperuser

# Change an existing user's password
python manage.py changepassword <username>
```

Useful shell examples:

```python
from members.models import Member

Member.objects.count()
Member.objects.all()
Member.objects.filter(membership="Monthly")
Member.objects.filter(city="Mumbai")
```

## Static Files

Static settings:

- `STATIC_URL = /static/`
- `STATIC_ROOT = staticfiles`
- WhiteNoise compression and manifest storage are enabled

Development static files are served automatically.

For production, run:

```powershell
python manage.py collectstatic --noinput
```

The current `staticfiles/` directory contains files collected by Django and is suitable for deployment review.

## Production Serving

Run the project with Gunicorn:

```powershell
gunicorn Gym_Mgt.wsgi:application
```

Bind to a specific address:

```powershell
gunicorn Gym_Mgt.wsgi:application --bind 0.0.0.0:8000
```

To enable WhiteNoise and prepare static files:

```powershell
python manage.py collectstatic --noinput
gunicorn Gym_Mgt.wsgi:application --bind 0.0.0.0:8000
```

Set `DEBUG=False` and a unique `SECRET_KEY` before production deployment.

## Vercel Deployment

A `vercel.json` file is included. Before deployment, verify that the WSGI entry point and project directory match the repository layout.

The current file references:

```text
Gym_Mgt_api/wsgi.py
```

This project currently provides:

```text
Gym_Mgt/wsgi.py
```

Adjust `vercel.json` if the Vercel project folder is not structured as `Gym_Mgt_api`. A configuration compatible with this current layout would generally be:

```json
{
  "builds": [
    {
      "src": "Gym_Mgt/wsgi.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "Gym_Mgt/wsgi.py"
    }
  ]
}
```

The `gymdb` SQLite file should not be treated as a durable database on ephemeral Vercel deployments. Use an externally hosted database for production.

## Common Commands

```powershell
# Activate virtual environment
.venv\Scripts\Activate.ps1

# Deactivate virtual environment
deactivate

# Install dependencies
python -m pip install -r requirements.txt

# Export installed package versions
python -m pip freeze > requirements.txt

# Run migrations and server
python manage.py migrate
python manage.py runserver

# Check and test
python manage.py check
python manage.py test

# Production static files
python manage.py collectstatic --noinput
gunicorn Gym_Mgt.wsgi:application --bind 0.0.0.0:8000
```

## Dependencies

| Package | Version |
|---|---|
| asgiref | 3.14.0 |
| Django | 6.1.4 |
| djangorestframework | 3.18.3 |
| gunicorn | 27.0.1 |
| mysqlclient | 2.3.2 |
| python-decouple | 3.8 |
| sqlparse | 0.6.1 |
| tzdata | 2026.6 |
| whitenoise | 6.12.0 |

`python-decouple` is imported by `settings.py`. Do not install the unrelated package named `decouple`; it does not provide the `config()` function used here.

## Troubleshooting

### `SECRET_KEY` or `.env` errors

Confirm `Gym_Mgt/.env` exists and contains `SECRET_KEY` and `DEBUG`.

### Virtual environment activation is blocked

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again.

### Module not found

Activate the virtual environment and install dependencies:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Migration or table errors

```powershell
python manage.py makemigrations
python manage.py migrate
```

### Static files are missing in production

```powershell
python manage.py collectstatic --noinput
```

## License

No license file is currently included. Add a license before distributing or publishing the project.
