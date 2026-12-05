# TaskHarbor

**A Django-based project and issue tracking platform.**

TaskHarbor helps teams organize projects, assign work, track issue progress, and keep discussions and activity in one place. It is being developed as a practical full-stack application emphasizing authentication, relational data modeling, authorization, maintainable Django structure, and automated testing.

> **Status:** Initial foundation. Features are being implemented incrementally. See [docs/ROADMAP.md](docs/ROADMAP.md) for verified progress.

## Technology stack

- Backend: Python and Django
- Database: SQLite for local development
- Frontend: HTML, CSS, Bootstrap 5, JavaScript
- Authentication: Django's built-in authentication system
- Testing: Django test framework
- Version control: Git and GitHub

## Planned capabilities

- Registration, login, and logout
- Project creation, editing, viewing, and deletion
- Project membership and role-aware access
- Issue creation, assignment, priorities, and status tracking
- Issue comments and activity history
- Dashboard summaries and issue statistics
- Search and filtering by project, status, and priority
- Server-side validation and automated tests

## Getting started

Clone the repository:

\`\`\`bash
git clone https://github.com/Altafahammad-01/TaskHarbor.git
cd TaskHarbor
\`\`\`

Create and activate a virtual environment:

\`\`\`bash
python3 -m venv .venv
source .venv/bin/activate
\`\`\`

Install dependencies:

\`\`\`bash
python -m pip install --upgrade pip
pip install -r requirements.txt
\`\`\`

Initialize the database and create an administrator:

\`\`\`bash
python manage.py migrate
python manage.py createsuperuser
\`\`\`

Start the development server:

\`\`\`bash
python manage.py runserver
\`\`\`

Open http://127.0.0.1:8000/ in your browser.

## Documentation

- [Architecture](docs/ARCHITECTURE.md) — app boundaries, data model direction, and design decisions.
- [Roadmap](docs/ROADMAP.md) — phased implementation and feature status.
- [Contributing](CONTRIBUTING.md) — development workflow and conventions.

## Development checks

\`\`\`bash
python manage.py check
python manage.py test
\`\`\`

## Initial repository structure

\`\`\`text
TaskHarbor/
├── config/             # Django settings and URL configuration
├── docs/               # Technical and project documentation
├── manage.py
├── requirements.txt
└── README.md
\`\`\`

Feature apps will be added as their roadmap phases are implemented.

## License

No license has been selected. Unless a license is added, all rights are reserved by the repository owner.
