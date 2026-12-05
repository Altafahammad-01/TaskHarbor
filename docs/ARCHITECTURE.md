# TaskHarbor Architecture

## Purpose
TaskHarbor is a server-rendered project and issue tracking application. Users organize projects, assign issues, monitor progress, and retain discussions and meaningful change history. This document records current implementation and intended design.

## Technology decisions

| Concern | Choice | Rationale |
|---|---|---|
| Backend | Python and Django | ORM, authentication, forms, admin, security features |
| Database | SQLite for development | Simple local setup |
| UI | Django templates, HTML, CSS, JavaScript | Responsive server-rendered interface without a separate SPA |
| Authentication | Django auth | Avoids custom password and session handling |
| Tests | Django TestCase | Built-in model, view, form, and permission testing |

The system is a Django monolith, not a separate SPA/API architecture.

## Current request flow
1. Browser sends an HTTP request.
2. Root URL configuration includes the accounts routes.
3. Views validate submitted data through Django forms.
4. Django authentication handles credentials and sessions.
5. Templates render the response.
6. Login-required protection restricts the dashboard to authenticated users.

## App boundaries

### Implemented: accounts
- Registration form based on Django's UserCreationForm.
- Required email field with case-insensitive uniqueness validation.
- Django's built-in login and logout views.
- POST-based logout form to prevent state changes through a GET request.
- Authentication-protected dashboard.
- Tests for registration, duplicate email, login, logout, and dashboard access.

### Planned: projects
- Project records, membership, and project-level access.

### Planned: issues
- Issue lifecycle, assignment, priorities, comments, and activity records.

### Planned: dashboard expansion
- Cross-project summaries and filtering after project and issue data exist.

Keep business rules close to the app that owns the data. Avoid abstractions that do not solve a real requirement.

## Core data model direction

### User
Use Django's configured user model (settings.AUTH_USER_MODEL) for relationships. Do not hard-code a concrete user class in foreign keys.

### Project
Expected fields: name, description, owner/creator, members, created timestamp, updated timestamp.

### Issue
Expected fields: project, title, description, reporter, optional assignee, priority, status, created timestamp, updated timestamp.
- Priority: Low, Medium, High.
- Status: Open, In Progress, Resolved, Closed.
- Each issue belongs to one project.
- Assignees must satisfy project membership rules.

### Issue comment
Expected fields: issue, author, body, and created timestamp.

### Activity record
Expected fields: related project and/or issue, actor, action/event description, and timestamp. Activity history should be append-oriented.

## Authorization principles
- Anonymous users can access only public authentication pages.
- The dashboard requires authentication.
- Authenticated users will view only projects they own or belong to, unless an explicit public-project feature is added.
- Membership and project management actions require appropriate roles.
- Issue creation, editing, assignment, and deletion must be checked against project access and role rules.
- Hiding a template button is not authorization. Enforce permissions in views and relevant querysets or service functions.

The exact role matrix will be documented when membership is implemented.

## Validation and integrity
- Validate submitted data with Django forms.
- Use foreign keys and database constraints for relational integrity.
- Validate project membership before assigning an issue.
- Use atomic transactions for multi-record operations that must succeed or fail together.
- Keep secrets and environment-specific settings out of version control.
- Retain Django CSRF protection for state-changing forms.

## Testing strategy
The accounts test suite covers registration, duplicate email validation, login, logout, and dashboard access. Future coverage must include model relationships and constraints, project visibility and permissions, issue lifecycle and assignment, comments/activity, and dashboard filters. A happy-path manual demo alone is not sufficient.

## Deployment considerations
SQLite is the development database. Before production deployment, reassess database choice, static-file handling, secret management, allowed hosts, HTTPS, logging, backups, and deployment configuration. Local development settings are not production-ready.
