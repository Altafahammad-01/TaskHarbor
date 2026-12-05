# TaskHarbor

**A Django-based project and issue tracking platform.**

TaskHarbor helps teams organize projects, assign work, track issue progress, and keep discussions and activity in one place. It is developed as a practical full-stack application emphasizing authentication, relational data modeling, authorization, maintainable Django structure, and automated testing.

> **Status:** Authentication and project-management implementations are in place; run the local test suite before treating this checkout as verified. See [docs/ROADMAP.md](docs/ROADMAP.md) for progress.

## Technology stack

- Backend: Python and Django
- Database: SQLite for local development
- Frontend: Django templates, HTML, CSS, responsive custom styling
- Authentication: Django's built-in authentication system
- Testing: Django test framework
- Version control: Git and GitHub

## Current capabilities

- User registration with case-insensitive unique email validation
- Login and POST-based logout
- Django password validation and authenticated dashboard
- Project creation, listing, detail, editing, and deletion
- Project ownership and member access isolation
- Add existing users by username as Manager or Member; remove project members
- Owner-enforced project and membership management
- Responsive shared navigation and project UI
- Automated tests for authentication, project workflows, and access control

## Planned capabilities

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

Open http://127.0.0.1:8000/ and sign in or register. Visit `/projects/` to manage projects. The Django admin is available at `/admin/`.

## Development checks

```bash
python manage.py check
python manage.py test
```

## Repository structure

```text
TaskHarbor/
├── accounts/              # Registration, authentication, dashboard, tests
├── projects/               # Project models, membership, CRUD, tests
│   ├── migrations/
│   └── static/projects/
├── config/                 # Django settings and root URL configuration
├── docs/                   # Architecture and roadmap
├── templates/
│   ├── accounts/
│   ├── projects/
│   └── base.html
├── manage.py
└── requirements.txt
```

## Documentation

- [Architecture](docs/ARCHITECTURE.md) — app boundaries, data model, and design decisions.
- [Roadmap](docs/ROADMAP.md) — phased implementation and feature status.
- [Contributing](CONTRIBUTING.md) — development workflow and conventions.

## Security and deployment note

The checked-in settings are for local development. The fallback secret key is not suitable for deployment. Configure a strong `DJANGO_SECRET_KEY`, set `DJANGO_DEBUG=False`, and configure `DJANGO_ALLOWED_HOSTS` before deploying. The `.env.example` file documents variable names; Django does not load that file automatically.

## License

No license has been selected. Unless a license is added, all rights are reserved by the repository owner.
