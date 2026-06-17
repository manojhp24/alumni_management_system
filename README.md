# Alumni Management System

The Alumni Management System is a clean, scalable, multi-app Django application designed to connect and manage relationships between alumni, students, and administrators. This project features a modular structure with segregated settings profiles, built-in PostgreSQL configurations via environment variables, and ready-to-compile Tailwind CSS structures.

## Tech Stack
- **Python**: 3.12+
- **Django**: 5.2+ (Django 5)
- **Database**: PostgreSQL (fallback to SQLite for quick local development tests)
- **Styling**: Tailwind CSS
- **Version Control**: Git

---

## Directory Structure

```text
alumni_management_system/
│
├── config/                      # Project core configuration directory
│   ├── settings/                # Split settings package
│   │   ├── __init__.py
│   │   ├── base.py              # Common settings across development and production
│   │   ├── development.py       # Development configurations (DEBUG=True, Debug Toolbar)
│   │   └── production.py        # Production configurations (DEBUG=False, Whitenoise, HTTPS enforcement)
│   ├── urls.py                  # Global URL configuration routes
│   ├── asgi.py                  # ASGI entry point for asynchronous servers
│   └── wsgi.py                  # WSGI entry point for synchronous web servers
│
├── apps/                        # Custom modular application directories
│   ├── __init__.py
│   ├── core/                    # Shared base logic, custom template tags, and utilities
│   ├── authentication/          # User login, registration, password resets, and user roles
│   ├── alumni/                  # Alumni profiles, work experience, education, search directories
│   ├── students/                # Student profiles, resume updates, search directories
│   ├── events/                  # Reunion events, seminars, RSVP management, event ticketing
│   ├── jobs/                    # Career board, jobs posting, job applications, referral tracking
│   ├── mentorship/              # Mentee-mentor mapping, consultation scheduling, goal tracking
│   ├── communications/          # Chat, messaging, forum discussions, email newsletter templates
│   ├── notifications/           # Real-time notifications, in-app push logs, email dispatchers
│   ├── reports/                 # Administrative metrics, exportable PDF/Excel reports
│   └── dashboard/               # Combined dashboard portals for different user roles
│
├── requirements/                # Decoupled python dependency configurations
│   ├── base.txt                 # Fundamental dependencies (Django, psycopg, django-environ)
│   ├── development.txt          # Developer packages (debug-toolbar, pytest-django, black)
│   └── production.txt           # Production deployment packages (gunicorn, whitenoise)
│
├── static/                      # Static assets directories
│   ├── src/
│   │   └── input.css            # Tailwind directives input file
│   ├── css/                     # Target folder for output compiled css
│   ├── js/                      # Frontend JavaScript files
│   └── images/                  # Static images (logos, placeholder graphics)
│
├── media/                       # Dynamic media files uploaded by users
├── templates/                   # Global HTML base layouts and overrides
├── tests/                       # Global/integration test suites
│
├── manage.py                    # Django management CLI utility (configured for development by default)
├── .env                         # Local environment variables containing secrets (git-ignored)
├── .env.example                 # Environment variable template for team onboarding
├── .gitignore                   # Excluded files list for version control
└── README.md                    # This project guide documentation
```

---

## Development Setup

### 1. Prerequisites
Ensure you have the following installed on your machine:
- Python 3.12+
- Git
- Node.js & npm (for compiling Tailwind CSS if using standard compiler tools)
- PostgreSQL database server

### 2. Environment Setup
Clone the repository and navigate to the project root:
```bash
git clone <repository_url>
cd alumni_management_system
```

Create and activate the virtual environment:
```powershell
# Windows PowerShell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Linux / MacOS
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Dependencies Installation
Install dependencies specifically required for development:
```bash
pip install -r requirements/development.txt
```

### 4. Configuration Variables
Copy the sample environment configuration file and adjust variables:
```bash
cp .env.example .env
```
Fill in the PostgreSQL database credentials in `.env` to match your local setup.

### 5. Running Check
Validate project settings:
```bash
python manage.py check
```

---

## Tailwind CSS Integration Setup

To compile Tailwind CSS, make sure you initialize `npm` (optional, or download stand-alone compiler) and compile the stylesheet:

1. **Initialize NPM** (if not already done):
   ```bash
   npm init -y
   npm install -D tailwindcss
   ```
2. **Compile CSS**:
   ```bash
   npx tailwindcss -i ./static/src/input.css -o ./static/css/output.css --watch
   ```
3. In your Django HTML templates, refer to the compiled CSS as:
   ```html
   {% load static %}
   <link rel="stylesheet" href="{% static 'css/output.css' %}">
   ```

---

## Running the Server

Run the development web server:
```bash
python manage.py runserver
```
*Note: The settings profile defaults to `config.settings.development`.*

To run using production settings locally to verify behavior:
```bash
python manage.py runserver --settings=config.settings.production
```
