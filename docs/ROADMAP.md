# TaskHarbor Roadmap

This file is the source of truth for progress. Mark a feature complete only after its implementation and relevant tests exist and have been verified locally.

## Phase 0 — Repository and foundation
- [x] Create public GitHub repository
- [x] Select project name and initial technology stack
- [x] Document purpose, architecture direction, and planned features
- [x] Add Django project configuration
- [x] Add dependency and environment configuration
- [ ] Verify baseline automated checks from a clean local checkout

## Phase 1 — Authentication and application shell
- [ ] Verify registration implementation and tests locally
- [ ] Verify login and POST-based logout
- [ ] Verify shared responsive layout and navigation
- [ ] Verify authentication-protected dashboard
- [ ] Pass authentication and navigation tests

## Phase 2 — Project management
- [ ] Create, list, view, update, and delete projects
- [ ] Project ownership and membership
- [ ] Project access and management permissions
- [ ] Model, form, view, and permission tests

## Phase 3 — Issue tracking
- [ ] Create, list, view, update, and delete issues
- [ ] Assign issues to eligible project members
- [ ] Priority levels: Low, Medium, High
- [ ] Statuses: Open, In Progress, Resolved, Closed
- [ ] Server-side validation and permission checks
- [ ] Issue lifecycle and assignment tests

## Phase 4 — Collaboration and audit trail
- [ ] Issue comments
- [ ] Activity history for meaningful changes
- [ ] Comment visibility and activity tests

## Phase 5 — Dashboard and discovery
- [ ] Project and issue summary cards
- [ ] Issue counts grouped by status and priority
- [ ] Search and filters by project, status, priority, and assignee
- [ ] Dashboard and filter tests

## Phase 6 — Quality and release readiness
- [ ] Run complete automated test suite
- [ ] Add sample/demo data instructions
- [ ] Review authorization and common web security risks
- [ ] Add screenshots after UI is stable
- [ ] Document known limitations
- [ ] Verify setup from a clean clone

## Definition of done
An item is complete only when implementation works, server-side validation and authorization are enforced where relevant, important success and failure paths are tested, and documentation reflects actual behavior.

## Progress log
- **2026-12-05:** Confirmed the existing public repository and established the initial project documentation.
- **2026-12-05:** Added the first authentication implementation batch: registration form, login/logout routes, protected dashboard, responsive templates, and automated tests. Local verification remains pending.
