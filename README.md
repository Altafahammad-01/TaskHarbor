# TaskHarbor

**A Django-based project and issue tracking platform.**

TaskHarbor helps teams organize projects, assign work, track issue progress, and keep discussions and activity in one place. It is being developed as a practical full-stack application emphasizing authentication, relational data modeling, authorization, maintainable Django structure, and automated testing.

> **Status:** Authentication implementation has been added; local test verification is pending. See [docs/ROADMAP.md](docs/ROADMAP.md) for verified progress.

## Technology stack

- Backend: Python and Django
- Database: SQLite for local development
- Frontend: Django templates, HTML, CSS, responsive custom styling
- Authentication: Django's built-in authentication system
- Testing: Django test framework
- Version control: Git and GitHub

## Current capabilities

- User registration with unique email validation
- Login and POST-based logout
- Django password validation
- Authenticated dashboard
- Responsive shared navigation and page layout
- Automated tests for registration, login, logout, and dashboard access

## Planned capabilities

- Project creation, editing, viewing, and deletion
- Project membership and role-aware access
- Issue creation, assignment, priorities, and status tracking
- Issue comments and activity history
- Dashboard summaries and issue statistics
- Search and filtering by project, status, and priority

## Getting started

Clone the repository:

```bash
git clone https://github.com/Altafahammad-01/TaskHarbor.git
cd TaskHarbor
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Initialize the database and create an administrator:

```bash
python manage.py migrate
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser. Register a user account or sign in with an existing account. The Django admin is available at http://127.0.0.1:8000/admin/.

## Development checks

```bash
python manage.py check
python manage.py test
```

## Repository structure

```text
TaskHarbor/
├── accounts/             # Registration, authentication routes, dashboard, tests
│   └── static/accounts/  # Application styles
├── config/               # Django settings and root URL configuration
├── docs/                 # Architecture and roadmap
├── templates/
│   ├── accounts/         # Login, registration, and dashboard pages
│   └── base.html         # Shared page layout
├── manage.py
└── requirements.txt
```

## Documentation

- [Architecture](docs/ARCHITECTURE.md) — app boundaries, data model direction, and design decisions.
- [Roadmap](docs/ROADMAP.md) — phased implementation and feature status.
- [Contributing](CONTRIBUTING.md) — development workflow and conventions.

## Security and deployment note

The checked-in settings are for local development. The fallback secret key is not suitable for deployment. Configure a strong `DJANGO_SECRET_KEY`, set `DJANGO_DEBUG=False`, and configure `DJANGO_ALLOWED_HOSTS` before deploying. The `.env.example` file documents variable names; Django does not load that file automatically.

## License

No license has been selected. Unless a license is added, all rights are reserved by the repository owner.
