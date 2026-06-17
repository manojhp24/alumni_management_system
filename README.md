# Alumni Management System

An enterprise-ready, high-performance, modular Django application designed to build, nurture, and automate relationships between institutional alumni, current students, faculty, and administrators. 

This platform uses a decoupled Django app-based architecture to separate domain boundaries (e.g., mentorship, jobs, notifications), a split settings structure for safe environment promotions, robust PostgreSQL configuration templates, and a pre-configured Tailwind CSS compile target.

---

## 📖 Table of Contents
1. [Project Vision & Target Audience](#project-vision--target-audience)
2. [Module & App Architecture (In-Depth)](#module--app-architecture-in-depth)
3. [Directory Tree Structure](#directory-tree-structure)
4. [Setting Splitting & Environments](#setting-splitting--environments)
5. [Database Configurations (PostgreSQL)](#database-configurations-postgresql)
6. [Tailwind CSS Integration & Assets Compilation](#tailwind-css-integration--assets-compilation)
7. [Installation & Local Setup](#installation--local-setup)
8. [Testing & Quality Assurance](#testing--quality-assurance)
9. [Production & Deployment Guide](#production--deployment-guide)
10. [Coding Standards & Contribution Guidelines](#coding-standards--contribution-guidelines)

---

## 🎯 Project Vision & Target Audience

The **Alumni Management System** aims to bridge the gap between academia and industry by offering an interactive ecosystem. It defines specific portals for:
- **Alumni**: To keep profiles updated, share job openings, offer mentorship sessions, sign up for reunion events, and donate/support institutional initiatives.
- **Students**: To search for mentors, apply for jobs/referrals shared by alumni, and RSVP to career guidance seminars.
- **Administrators**: To manage user validations, view reports on alumni employment rates, schedule newsletters, and coordinate institutional milestones.

---

## 🏛️ Module & App Architecture (In-Depth)

The project separates logic into distinct Django apps under the `apps/` namespace. Below is a detailed breakdown of each app, its responsibilities, and the planned data structures for future implementation.

### 1. `apps.core`
- **Purpose**: Serves as the shared utilities engine. Holds base models, common mixins, custom middleware, global templates, template tags, and helper functions (e.g., date formats, file upload path generators).
- **Core Concepts**:
  - `TimeStampedModel`: An abstract class providing `created_at` and `updated_at` timestamps for all tables.
  - Custom file validation logic and error handlers.

### 2. `apps.authentication`
- **Purpose**: Handles authentication, user onboarding, role enforcement, and secure credentials management.
- **Core Concepts**:
  - `CustomUser`: A unified model extending `AbstractUser` to support multiple roles (`Admin`, `Alumni`, `Student`, `Faculty`).
  - `UserProfile`: Role-based extension profiles.
  - Multi-Factor Authentication (MFA) hooks and social login integration.

### 3. `apps.alumni`
- **Purpose**: Manages alumni profiles, job histories, education paths, professional achievements, and public directory visibility.
- **Core Concepts**:
  - `AlumniProfile`: Rich profile data including summary, industry, skills, and current location.
  - `WorkExperience`: Record of companies worked for, titles, duration, and roles.
  - `EducationHistory`: Record of degrees obtained from the host institution and elsewhere.

### 4. `apps.students`
- **Purpose**: Manages profile registrations for active students, graduation details, skills development logs, and resume uploads.
- **Core Concepts**:
  - `StudentProfile`: Major, enrollment year, CGPA, graduation expectations, and interest tags.
  - `Resume`: Uploaded documents paired with version histories.

### 5. `apps.events`
- **Purpose**: Schedules reunions, networking events, mock interviews, webinars, and handles RSVPs, ticketing, and event feedback loops.
- **Core Concepts**:
  - `Event`: Event details (title, content, type (virtual/physical), date, location/URL, host).
  - `RSVP`: Tracks user attendance response and check-in codes.
  - `Feedback`: Anonymous/named feedback reports submitted by attendees.

### 6. `apps.jobs`
- **Purpose**: A private career bulletin board where alumni can post opportunities, and students/other alumni can apply or request internal referrals.
- **Core Concepts**:
  - `JobPosting`: Title, description, company, salary bounds, location type (remote/hybrid/onsite), and referrer info.
  - `JobApplication`: Track application date, status (applied, screening, interviewed, offer, rejected), and custom cover letter files.

### 7. `apps.mentorship`
- **Purpose**: Coordinates mentor-mentee matches, structures guidance sessions, tracks goals, and schedules online meetings.
- **Core Concepts**:
  - `MentorshipProgram`: Setup constraints (duration, max mentees).
  - `MentorshipMatch`: Pair logs connecting an alumnus mentor with a student mentee.
  - `MentorshipSession`: Scheduled dates, session agendas, and action items.

### 8. `apps.communications`
- **Purpose**: Powers interactive chat rooms, direct messages, newsletter broadcasts, and community forum discussions.
- **Core Concepts**:
  - `Thread` & `DirectMessage`: Secure end-to-end messaging schemas.
  - `ForumCategory` & `ForumPost`: Structured discussion boards.
  - `NewsletterCampaign`: Log of scheduled mass mails and unsubscribe targets.

### 9. `apps.notifications`
- **Purpose**: The notification routing system. Distributes real-time browser alerts, web push payloads, SMS warnings, or emails depending on user preferences.
- **Core Concepts**:
  - `Notification`: Target user, verb, description, status (read/unread), and link context.
  - `NotificationPreference`: User configs for opting in/out of specific channels.

### 10. `apps.reports`
- **Purpose**: Compiles institutional metrics (employment rates, geographic distributions, donation totals, user engagement metrics) into downloadable files (PDF, CSV, XLSX) or interactive graphs.
- **Core Concepts**:
  - `ReportTemplate`: Preserved query variables for recurring report compilations.
  - `GeneratedReport`: File storage records of historical exports.

### 11. `apps.dashboard`
- **Purpose**: Prepares role-specific aggregate views. When a user logs in, the dashboard app queries all relevant modules to construct a customized control panel.
- **Core Concepts**:
  - `WidgetPreference`: Allows admins and alumni to pin graphs, recent messages, upcoming events, or task lists.

---

## 📂 Directory Tree Structure

Below is the layout of the project, including the configuration of directories that will populate as development moves forward:

```text
alumni_management_system/
│
├── config/                      # Root configuration module
│   ├── settings/                # Environment-segregated Django settings
│   │   ├── __init__.py          # Identifies directory as python package
│   │   ├── base.py              # Shared parameters (Installed apps, middleware, template setup)
│   │   ├── development.py       # Development defaults (DEBUG=True, console emails, debug-toolbar)
│   │   └── production.py        # Secure parameters (DEBUG=False, security cookies, HSTS)
│   ├── urls.py                  # Project-wide URL root maps
│   ├── asgi.py                  # ASGI entrypoint for Channel/Websocket integrations
│   └── wsgi.py                  # WSGI entrypoint for standard production web servers
│
├── apps/                        # Custom modular application package
│   ├── __init__.py
│   ├── core/                    # Shared infrastructure
│   ├── authentication/          # User directories, onboarding
│   ├── alumni/                  # Alumni experiences
│   ├── students/                # Student profiles
│   ├── events/                  # Reunions, seminars
│   ├── jobs/                    # Career referrals and listings
│   ├── mentorship/              # Matchings, consultations
│   ├── communications/          # Forums, chats
│   ├── notifications/           # Multichannel alerts
│   ├── reports/                 # Statistics, data exports
│   └── dashboard/               # Main administration control panels
│
├── requirements/                # Split dependency catalogs
│   ├── base.txt                 # Core dependencies (Django, psycopg, django-environ)
│   ├── development.txt          # Development packages (pytest, black, debug-toolbar)
│   └── production.txt           # Deployment configurations (gunicorn, whitenoise)
│
├── static/                      # Static assets directories
│   ├── src/                     # Source styles
│   │   └── input.css            # Tailwind directives file
│   ├── css/                     # Target folder for output compiled css
│   ├── js/                      # General frontend scripting
│   └── images/                  # Graphics and logotypes
│
├── media/                       # Dynamic uploads folder (Git ignored)
├── templates/                   # Project wide HTML layout targets
├── tests/                       # Integration test folder
│
├── manage.py                    # CLI utility (defaulted to settings.development)
├── .env                         # Custom secrets folder (Git ignored)
├── .env.example                 # Public environment template
├── .gitignore                   # Excluded file paths
├── tailwind.config.js           # Tailwind content mapping config
└── README.md                    # Detailed project specification documentation
```

---

## ⚙️ Setting Splitting & Environments

Instead of a monolithic `settings.py`, configurations are segregated under `config/settings/` and run using inheritance patterns.

```
       [ base.py (Common configurations) ]
                  /              \
                 /                \
 [ development.py ]              [ production.py ]
 (Local DB, Debug Mode,          (Security Headers, Whitenoise,
  Console mail backend,           Postgres production SSL,
  Debug Toolbar activation)      HSTS configuration)
```

To switch environments, configure the `DJANGO_SETTINGS_MODULE` environment variable:
- **Local Development**: `DJANGO_SETTINGS_MODULE=config.settings.development` (defaulted automatically inside `manage.py`)
- **Production Environment**: `DJANGO_SETTINGS_MODULE=config.settings.production`

---

## 🗄️ Database Configurations (PostgreSQL)

The system is set up to read database credentials using the `DATABASE_URL` format parsed by `django-environ`.

### Environment Setup in `.env`:
```ini
# Format: postgres://USER:PASSWORD@HOST:PORT/DB_NAME
DATABASE_URL=postgres://alumni_admin:securepassword@127.0.0.1:5432/alumni_db
```

### Fallback Behavior:
If `DATABASE_URL` is omitted, the base configuration falls back to a local `sqlite3` setup (`db.sqlite3`) for quick tests, ensuring developer onboarding is friction-free.

---

## 🎨 Tailwind CSS Integration & Assets Compilation

The styling system uses vanilla Tailwind CSS, eliminating excessive CSS file sizes by purging unused classes during compile checks.

### Tailwind config (`tailwind.config.js`)
It scans all HTML files under the root template layout and individual application templates:
```js
module.exports = {
  content: [
    "./templates/**/*.html",
    "./apps/**/templates/**/*.html",
    "./static/**/*.js",
  ],
  // ... custom themes and colors
}
```

### Compilation Pipeline:
To compile and build Tailwind CSS assets:
1. Ensure Node.js is installed.
2. Initialize Node package configurations:
   ```bash
   npm init -y
   npm install -D tailwindcss
   ```
3. Run compilation in watch mode for active editing:
   ```bash
   npx tailwindcss -i ./static/src/input.css -o ./static/css/output.css --watch
   ```
4. Run compilation in production build mode (compressed/minified):
   ```bash
   npx tailwindcss -i ./static/src/input.css -o ./static/css/output.css --minify
   ```
5. Include compiled files in templates:
   ```html
   {% load static %}
   <link rel="stylesheet" href="{% static 'css/output.css' %}">
   ```

---

## 🛠️ Installation & Local Setup

1. **Clone project:**
   ```bash
   git clone <repository_url>
   cd alumni_management_system
   ```

2. **Establish environment:**
   ```bash
   python -m venv .venv
   ```

3. **Activate Environment:**
   * **Windows PowerShell**: `.\.venv\Scripts\Activate.ps1`
   * **Linux/MacOS**: `source .venv/bin/activate`

4. **Install development requirements:**
   ```bash
   pip install -r requirements/development.txt
   ```

5. **Initialize `.env` variables:**
   ```bash
   cp .env.example .env
   ```
   *Edit database connections inside `.env` to match your local setup.*

6. **Validate environment integrations:**
   ```bash
   python manage.py check
   ```

7. **Run development server:**
   ```bash
   python manage.py runserver
   ```

---

## 🧪 Testing & Quality Assurance

Quality assurance integrations are ready-configured.

- **Check Coding Style (Black formatter)**:
  ```bash
  black --check .
  ```
- **Execute Pytest Suite**:
  ```bash
  pytest
  ```
  *(Tests are separated inside global `tests/` folder and individual app packages `apps/<app_name>/tests.py`)*

---

## 🚀 Production & Deployment Guide

Prior to launching production distributions, check the production checklist:

1. **Toggle Settings Profile**:
   Ensure `DJANGO_SETTINGS_MODULE` is set to `config.settings.production`.
2. **Collect Static Files**:
   Compile the Tailwind CSS stylesheet, then run Django's static compiler:
   ```bash
   python manage.py collectstatic --noinput
   ```
   *Note: In production mode, Whitenoise compresses and caches static assets automatically.*
3. **Configure Web Gateway (Gunicorn)**:
   Run using standard WSGI runners:
   ```bash
   gunicorn config.wsgi:application --bind 0.0.0.0:8000
   ```
4. **Configure ASGI for WebSockets (Uvicorn)**:
   If using real-time direct chats (via Django Channels):
   ```bash
   uvicorn config.asgi:application --host 0.0.0.0 --port 8000
   ```

---

## 📝 Coding Standards & Contribution Guidelines

- **PEP 8**: All Python modifications must follow PEP 8 standards.
- **Code Formatter**: Code formatting is enforced using `black` with default configurations (e.g. line length limits).
- **Docstrings**: All classes, models, views, and helpers must include structured docstrings outlining inputs, outputs, and behaviors.
- **Clean Architecture**: Never perform cross-app database relationships without carefully considering dependency chains. Keep apps decoupled; use signals or services for cross-module workflows.
