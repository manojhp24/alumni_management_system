# Student Alumni Management System (SAMS)

An enterprise-ready, high-performance, modular Django application designed to build, nurture, and automate relationships between institutional alumni, current students, faculty, and administrators. 

This platform uses a decoupled Django app-based architecture to separate domain boundaries, a split settings structure for safe environment promotions, robust SQLite/PostgreSQL configuration templates, and a pre-configured Tailwind CSS compile target.

---

## 📖 Table of Contents
1. [Project Vision & Target Audience](#project-vision--target-audience)
2. [Module & App Architecture (In-Depth)](#module--app-architecture-in-depth)
3. [Directory Tree Structure](#directory-tree-structure)
4. [Setting Splitting & Environments](#setting-splitting--environments)
5. [Database Configurations (PostgreSQL/SQLite)](#database-configurations-postgresqlsqlite)
6. [Tailwind CSS Integration & Assets Compilation](#tailwind-css-integration--assets-compilation)
7. [Installation & Local Setup (Quickstart)](#installation--local-setup-quickstart)
8. [Testing & Quality Assurance](#testing--quality-assurance)
9. [Production & Deployment Guide](#production--deployment-guide)
10. [Coding Standards & Contribution Guidelines](#coding-standards--contribution-guidelines)

---

## 🎯 Project Vision & Target Audience

The **Student Alumni Management System** aims to bridge the gap between academia and industry by offering an interactive ecosystem. It defines specific portals for:
- **Alumni**: To keep profiles updated, share job openings, offer mentorship sessions, sign up for reunion events, and donate/support institutional initiatives.
- **Students**: To search for mentors, apply for jobs/referrals shared by alumni, and RSVP to career guidance seminars.
- **Administrators**: To manage user validations, view reports on alumni employment rates, schedule announcements, and coordinate institutional settings.

---

## 🏛️ Module & App Architecture (In-Depth)

The project separates logic into **13 modular Django apps** under the `apps/` namespace following domain-driven design principles:

### 1. `apps.accounts`
- **Purpose**: User authentication, registration forms (Student & Alumni), login/logout routing, and Role-Based Access Control.

### 2. `apps.common`
- **Purpose**: Holds cross-cutting utilities like custom decorators (`@student_required`, `@alumni_required`, `@admin_required`), permission mixins, and the global user role/theme context processor.

### 3. `apps.core`
- **Purpose**: Shared infrastructure, including abstract base models (`BaseModel` with timestamps) and global context processors/middleware (e.g., system settings, maintenance mode).

### 4. `apps.profiles`
- **Purpose**: Manages rich Student and Alumni profile schemas and editing forms.

### 5. `apps.dashboard`
- **Purpose**: Prepares personalized, interactive dashboards with analytical widgets and aggregates for Students, Alumni, and Admins.

### 6. `apps.directory`
- **Purpose**: A searchable public directory with advanced filters (by department, graduation batch, etc.) for students to locate alumni.

### 7. `apps.communication`
- **Purpose**: Manages mentorship, career guidance, and networking request connections.

### 8. `apps.events`
- **Purpose**: Manages seminar and reunion event scheduling, student RSVPs, attendance tracking, and check-ins.

### 9. `apps.notices`
- **Purpose**: Announcements notice board with target audiences and tracking of user read status.

### 10. `apps.feedback`
- **Purpose**: User feedback submission channel and admin resolution dashboards.

### 11. `apps.jobs`
- **Purpose**: Placement and job portal where alumni post openings/internships and students apply.

### 12. `apps.reports`
- **Purpose**: Administrative reports and multi-format data exports (PDF, Excel, CSV).

### 13. `apps.settings_app`
- **Purpose**: Global college profile metadata and master data configuration CRUDs (Departments, Batches, Courses, Companies, Categories).

---

## 📂 Directory Tree Structure

```text
alumni_management_system/
│
├── config/                      # Root configuration module
│   ├── settings/                # Environment-segregated Django settings
│   │   ├── __init__.py
│   │   ├── base.py              # Shared parameters
│   │   ├── development.py       # Development configurations
│   │   └── production.py        # Secure production parameters
│   ├── urls.py                  # Project-wide URL root maps
│   ├── asgi.py
│   └── wsgi.py
│
├── apps/                        # Custom modular application package
│   ├── accounts/                # Registration & Authentication
│   ├── common/                  # Shared decorators & mixins
│   ├── core/                    # BaseModel and core helpers
│   ├── profiles/                # Student & Alumni profiles
│   ├── dashboard/               # Personalized dashboards
│   ├── directory/               # Searchable directory
│   ├── communication/           # Mentorship request tracking
│   ├── events/                  # Seminars & RSVPs
│   ├── notices/                 # Notices & announcements
│   ├── feedback/                # Feedback & suggestions
│   ├── jobs/                    # Career board & job applications
│   ├── reports/                 # Statistics & exports
│   └── settings_app/            # Settings & master data CRUDs
│
├── static/                      # Static assets directories
│   ├── src/                     # Source styles (Tailwind directives)
│   ├── css/                     # Compiled styles (output.css)
│   ├── js/                      # erp.js, login.js, register.js
│   └── images/                  # Graphics & logos
│
├── media/                       # Dynamic uploads folder (resumes, logos)
├── templates/                   # Project-wide HTML layouts
├── manage.py                    # CLI entrypoint
└── README.md
```

---

## ⚙️ Setting Splitting & Environments

Configurations are segregated under `config/settings/` and run using inheritance:
- **Local Development**: `DJANGO_SETTINGS_MODULE=config.settings.development` (defaulted automatically inside `manage.py`)
- **Production Environment**: `DJANGO_SETTINGS_MODULE=config.settings.production`

---

## 🗄️ Database Configurations (PostgreSQL/SQLite)

The system parses `DATABASE_URL` via `django-environ`.
- **SQLite Fallback**: If `DATABASE_URL` is omitted from `.env`, SAMS falls back automatically to a local `db.sqlite3` file for seamless zero-setup development.

---

## 🎨 Tailwind CSS Integration & Assets Compilation

The styling system uses vanilla Tailwind CSS.
To compile and build Tailwind CSS assets:
1. Ensure Node.js is installed.
2. Install npm dependencies:
   ```bash
   npm install
   ```
3. Run compiler in watch mode (for active development editing):
   ```bash
   npx tailwindcss -i ./static/src/input.css -o ./static/css/output.css --watch
   ```
   *(Windows PowerShell shortcut: Run `.\static\compile_css.ps1`)*

---

## 🛠️ Installation & Local Setup (Quickstart)

Follow these steps to set up and run the project on a new development device:

1. **Clone the project:**
   ```bash
   git clone <repository_url>
   cd alumni_management_system
   ```

2. **Establish Python virtual environment:**
   ```bash
   python -m venv .venv
   ```

3. **Activate the environment:**
   - **Windows PowerShell**: `.\.venv\Scripts\Activate.ps1`
   - **Linux/macOS**: `source .venv/bin/activate`

4. **Install project dependencies:**
   ```bash
   pip install -r requirements/base.txt
   ```
   *(For development/testing tools, run: `pip install -r requirements/development.txt`)*

5. **Initialize environment variables:**
   ```bash
   cp .env.example .env
   ```
   *Note: Open `.env` and configure a unique `SECRET_KEY`, set `DEBUG=True`, and optionally configure `DATABASE_URL` if using PostgreSQL.*

6. **Generate and Run Database Migrations:**
   Generate the modular database migration files:
   ```bash
   python manage.py makemigrations profiles communication events feedback jobs notices settings_app
   ```
   Apply the migrations (if using an existing database with matching SAMS tables, use `--fake-initial` to prevent recreate errors):
   ```bash
   python manage.py migrate --fake-initial
   ```

7. **Seed Default Master Data (Optional):**
   ```bash
   python scratch/seed_data.py
   ```

8. **Compile Tailwind CSS:**
   ```bash
   npm install
   npx tailwindcss -i ./static/src/input.css -o ./static/css/output.css --minify
   ```

9. **Run the local Development Server:**
   ```bash
   python manage.py runserver
   ```
   *Your SAMS application will be running locally at http://127.0.0.1:8000/*

---

## 🧪 Testing & Quality Assurance

- **Run Django Test Suite**:
  ```bash
  python manage.py test
  ```

- **Run Formatting Check (Black)**:
  ```bash
  black --check .
  ```

---

## 🚀 Production & Deployment Guide

1. **Toggle Settings Profile**:
   Ensure `DJANGO_SETTINGS_MODULE` is set to `config.settings.production` in your environment.
2. **Collect Static Files**:
   Compile the Tailwind CSS stylesheet, then run Django's static compiler:
   ```bash
   python manage.py collectstatic --noinput
   ```
3. **Configure Web Gateway (Gunicorn)**:
   ```bash
   gunicorn config.wsgi:application --bind 0.0.0.0:8000
   ```
