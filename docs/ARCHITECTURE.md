# TaskHarbor Architecture

## Purpose
TaskHarbor is a server-rendered project and issue tracking application. Users organize projects, assign issues, monitor progress, and retain discussions and meaningful change history.

## Technology decisions

| Concern | Choice | Rationale |
|---|---|---|
| Backend | Python and Django | ORM, authentication, forms, admin, security features |
| Database | SQLite for development | Simple local setup |
| UI | Django templates, HTML, CSS, JavaScript | Responsive server-rendered interface without a separate SPA |
| Authentication | Django auth | Avoids custom password and session handling |
| Tests | Django TestCase | Built-in model, view, form, and permission testing |

The system is a Django monolith, not a separate SPA/API architecture.

## Current app boundaries

### accounts
- Registration form based on Django's UserCreationForm.
- Required email field with case-insensitive uniqueness validation.
- Django built-in login and logout views; logout uses POST.
- Authentication-protected dashboard.

### projects
- Project records with name, description, owner, and timestamps.
- Explicit ProjectMembership through model connecting users and projects.
- Membership roles: Manager and Member.
- Project listing limited to projects owned by or joined by the current user.
- Project details hidden from non-members (404).
- Only the project owner can edit/delete the project or add/remove members (403 for unauthorized attempts).
- Existing TaskHarbor users are added by username; invitations by email are not implemented.

### issues (planned)
- Issue lifecycle, assignment, priorities, comments, and activity records.

## Request flow
1. Browser sends an HTTP request.
2. Root URL configuration routes it to the owning app.
3. Views validate submitted data through Django forms.
4. Models and the ORM read or write relational data.
5. Templates render the response.
6. Authentication and authorization protect private operations.

## Data model

### User
Use Django's configured user model (`settings.AUTH_USER_MODEL`) for relationships.

### Project
- `name`, `description`, `owner`, `created_at`, `updated_at`.
- Owner is a foreign key to the configured user model.
- Members are exposed through a many-to-many relation using ProjectMembership.

### ProjectMembership
- Foreign keys to Project and User.
- Role choices: `manager` or `member`.
- Unique constraint on `(project, user)` prevents duplicate membership.
- Project owner is not duplicated as a membership; ownership grants full project access.

### Issue (planned)
Expected fields: project, title, description, reporter, optional assignee, priority, status, created timestamp, updated timestamp.
- Priority: Low, Medium, High.
- Status: Open, In Progress, Resolved, Closed.
- Assignees must satisfy project membership rules.

### Issue comment and activity record (planned)
Comments store issue, author, body, and timestamp. Activity records are append-oriented and store actor, event, related project/issue, and timestamp.

## Authorization principles
- Anonymous users can access only public authentication pages.
- Project list includes only projects owned by or joined by the authenticated user.
- Non-members cannot access project details.
- Project ownership is required for project editing, deletion, and member management.
- Manager and Member are membership labels for the upcoming issue workflow; currently neither role grants project administration privileges.
- Hiding a template button is not authorization. Enforce permissions in views and querysets.

## Validation and integrity
- Validate submitted data with Django forms.
- Use foreign keys and database constraints for relational integrity.
- Unique project membership is enforced by the database.
- Keep secrets and environment-specific settings out of version control.
- Retain Django CSRF protection for state-changing forms.

## Testing strategy
Authentication tests cover registration, duplicate email validation, login, logout, and dashboard access. Project tests cover creation, visibility, membership, owner-only management, deletion, and anonymous access. Future tests must cover issue lifecycle and assignment, comments/activity, and dashboard filters.

## Deployment considerations
SQLite is the development database. Before production deployment, reassess database choice, static-file handling, secret management, allowed hosts, HTTPS, logging, backups, and deployment configuration. Local development settings are not production-ready.
