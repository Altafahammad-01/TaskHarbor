# TaskHarbor Roadmap

This file is the source of truth for progress. Mark a feature complete only after its implementation and relevant tests exist and have been verified locally.

## Phase 0 — Repository and foundation
- [x] Create public GitHub repository
- [x] Select project name and initial technology stack
- [x] Document purpose, architecture direction, and planned features
- [x] Add Django project configuration
- [x] Add dependency and environment configuration
- [x] Verify baseline automated checks from a clean local checkout

## Phase 1 — Authentication and application shell
- [x] Registration, login, and POST-based logout implementation
- [x] Shared responsive layout and navigation
- [x] Authentication-protected dashboard
- [x] Authentication tests (8 tests passed locally on 2026-12-05)

## Phase 2 — Project management
- [ ] Verify project migrations and tests locally
- [x] Create, list, view, update, and delete project implementation
- [x] Project ownership and membership model
- [x] Owner-enforced project and membership management
- [x] Member roles: Manager and Member
- [ ] Pass project model, form, view, and permission tests locally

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
- **2026-12-05:** Added authentication implementation and verified its eight automated tests locally.
- **2026-12-05:** Added project CRUD, ownership, member roles, membership management, and authorization tests. Local verification is pending.
