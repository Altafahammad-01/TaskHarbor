# Contributing to TaskHarbor

## Local setup
1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run migrations: `python manage.py migrate`.
5. Start the server: `python manage.py runserver`.

## Working conventions
- Keep Django apps focused on a clear domain.
- Use Django forms for submitted data.
- Enforce access control in views; template conditionals are not security controls.
- Use the configured Django user model for user relationships.
- Add or update tests when changing behavior.
- Keep secrets, local databases, virtual environments, and generated files out of Git.
- Update README, architecture notes, and roadmap when behavior or design decisions change.

## Before committing
Run `python manage.py check` and `python manage.py test`.

Use clear imperative commit messages, such as `feat: add project membership management`, `fix: prevent assigning issues to non-members`, `test: cover project access permissions`, or `docs: update issue workflow documentation`.

Do not mark a roadmap item complete until its implementation and relevant tests are in place.
