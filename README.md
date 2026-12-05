# TaskHarbor

**A Django-based project and issue tracking application for small teams.**

TaskHarbor provides a shared workspace where users can create projects, collaborate through role-based memberships, and track issues from reporting through resolution. It uses Django's server-rendered architecture and emphasizes relational data modeling, server-side authorization, form validation, and automated tests.

## Features

### Authentication
- User registration with required, case-insensitive unique email validation.
- Login and POST-based logout using Django authentication.
- Password validation through Django's configured validators.
- Authentication-protected dashboard.

### Project management
- Create, view, update, and delete projects.
- Project owners can add existing TaskHarbor users by username.
- Membership roles: **Manager** and **Member**.
- Project owners control project editing, deletion, and membership management.
- Users can only list and access projects they own or have joined.

### Issue tracking
- Create, view, update, and delete issues within a project.
- Assign issues to the project owner or an eligible project member.
- Priority levels: **Low**, **Medium**, and **High**.
- Statuses: **Open**, **In Progress**, **Resolved**, and **Closed**.
- Issues record a reporter, optional assignee, and creation/update timestamps.
- Project members can view project issues. Issue reporters, project owners, and project managers can edit or delete issues.

### Dashboard
- Live counts for projects and issues accessible to the signed-in user.
- Issue counts for Open and Resolved statuses.
- Dashboard statistics exclude projects the user cannot access.

## Technology stack

| Layer | Technology |
|---|---|
| Backend | Python, Django 5.2 |
| Database | SQLite (local development) |
| Frontend | Django templates, HTML, CSS |
| Authentication | Django built-in authentication |
| Data access | Django ORM |
| Testing | Django `TestCase` |
| Version control | Git and GitHub |

TaskHarbor is a **server-rendered Django monolith**. It does not currently use a separate frontend SPA or public REST API.

## Getting started

### Prerequisites
- Python 3.10 or later
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/Altafahammad-01/TaskHarbor.git
cd TaskHarbor
```

### 2. Create and activate a virtual environment

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Create an administrator (optional)

```bash
python manage.py createsuperuser
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser. Register an account or sign in. Projects are available at `/projects/`; the Django admin is available at `/admin/`.

## Run the tests and checks

Run Django's configuration check:

```bash
python manage.py check
```

Check whether model changes require new migrations:

```bash
python manage.py makemigrations --check --dry-run
```

Run the complete automated test suite:

```bash
python manage.py test
```

The repository includes tests for registration, authentication, dashboard access and statistics, project workflows, membership, and project access permissions. Issue lifecycle and issue-permission test coverage should be expanded further.

## Project structure

```text
TaskHarbor/
├── accounts/
│   ├── migrations/
│   ├── forms.py
│   ├── tests.py
│   └── views.py
├── projects/
│   ├── migrations/
│   ├── static/projects/
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── config/
│   ├── settings.py
│   └── urls.py
├── docs/
│   ├── ARCHITECTURE.md
│   └── ROADMAP.md
├── templates/
│   ├── accounts/
│   ├── projects/
│   └── base.html
├── manage.py
└── requirements.txt
```

## Data model overview

- **Project** belongs to an owner and has a many-to-many relationship with users through `ProjectMembership`.
- **ProjectMembership** stores the user's role in a project and enforces one membership per project/user pair.
- **Issue** belongs to a project and records its reporter, optional assignee, priority, status, and timestamps.

The project owner is not duplicated as a membership. Issue assignees are restricted by the issue form to the project owner and project members.

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the architecture and authorization design.

## Current limitations

- Projects and issues are managed through server-rendered pages; there is no separate REST API or SPA.
- Users are added by existing username; email invitations are not implemented.
- Issue comments and activity history are not implemented.
- Search, filtering, and pagination are not implemented.
- Dashboard summaries currently show project totals and total, open, and resolved issue counts; they do not yet provide full status/priority breakdowns.
- SQLite is configured for local development, not as a production deployment recommendation.

## Security and deployment

The checked-in settings are intended for local development. Before deployment:

- Set a strong, private `DJANGO_SECRET_KEY`.
- Set `DJANGO_DEBUG=False`.
- Configure `DJANGO_ALLOWED_HOSTS` for the deployment host.
- Use a production-appropriate database and configure static-file serving, HTTPS, logging, backups, and secure cookie settings.
- Review the Django deployment checklist: https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

The `.env.example` file documents environment variable names; Django does not load that file automatically.

## License

No license has been selected. Unless a license is added, all rights are reserved by the repository owner.