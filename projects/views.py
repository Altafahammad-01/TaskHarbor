
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import Http404, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import AddMemberForm, IssueForm, ProjectForm
from .models import Issue, Project, ProjectMembership


def visible_projects(user):
    return Project.objects.filter(
        Q(owner=user) | Q(members=user)
    ).distinct()


def get_visible_project(user, pk):
    project = get_object_or_404(
        Project.objects.select_related("owner"),
        pk=pk,
    )

    if (
        project.owner_id != user.pk
        and not project.members.filter(pk=user.pk).exists()
    ):
        raise Http404("Project not found")

    return project


def is_owner(project, user):
    return project.owner_id == user.pk


def can_manage_project(project, user):
    if is_owner(project, user):
        return True

    return ProjectMembership.objects.filter(
        project=project,
        user=user,
        role=ProjectMembership.Role.MANAGER,
    ).exists()


@login_required
def project_list(request):
    projects = visible_projects(request.user).select_related("owner")

    return render(
        request,
        "projects/project_list.html",
        {"projects": projects},
    )


@login_required
def project_create(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)

        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()

            messages.success(request, "Project created successfully.")
            return redirect("project_detail", pk=project.pk)
    else:
        form = ProjectForm()

    return render(request, "projects/project_form.html", {
        "form": form,
        "page_title": "Create project",
    })


@login_required
def project_detail(request, pk):
    project = get_visible_project(request.user, pk)

    memberships = project.memberships.select_related("user")
    issues = project.issues.select_related("reporter", "assignee")

    return render(request, "projects/project_detail.html", {
        "project": project,
        "memberships": memberships,
        "issues": issues,
        "is_project_owner": is_owner(project, request.user),
        "can_manage_project": can_manage_project(project, request.user),
        "open_count": issues.filter(status=Issue.Status.OPEN).count(),
        "progress_count": issues.filter(
            status=Issue.Status.IN_PROGRESS
        ).count(),
        "resolved_count": issues.filter(
            status=Issue.Status.RESOLVED
        ).count(),
    })

@login_required
def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if not is_owner(project, request.user):
        return HttpResponseForbidden(
            "Only the project owner can edit this project."
        )

    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)

        if form.is_valid():
            form.save()
            messages.success(request, "Project details updated.")
            return redirect("project_detail", pk=project.pk)
    else:
        form = ProjectForm(instance=project)

    return render(request, "projects/project_form.html", {
        "form": form,
        "project": project,
        "page_title": "Edit project",
    })


@login_required
@require_POST
def project_delete(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if not is_owner(project, request.user):
        return HttpResponseForbidden(
            "Only the project owner can delete this project."
        )

    project.delete()
    messages.success(request, "Project deleted.")
    return redirect("project_list")


@login_required
@require_POST
def member_add(request, pk):
    project = get_object_or_404(Project, pk=pk)

    if not is_owner(project, request.user):
        return HttpResponseForbidden(
            "Only the project owner can manage members."
        )

    form = AddMemberForm(request.POST, project=project)

    if form.is_valid():
        form.save()
        messages.success(
            request,
            f"{form.cleaned_data['username']} was added to the project.",
        )
    else:
        for error in form.errors.values():
            messages.error(request, " ".join(error))

    return redirect("project_detail", pk=project.pk)


@login_required
@require_POST
def member_remove(request, pk, user_id):
    project = get_object_or_404(Project, pk=pk)

    if not is_owner(project, request.user):
        return HttpResponseForbidden(
            "Only the project owner can manage members."
        )

    membership = get_object_or_404(
        ProjectMembership,
        project=project,
        user_id=user_id,
    )

    membership.delete()
    messages.success(request, "Project member removed.")

    return redirect("project_detail", pk=project.pk)


@login_required
def issue_create(request, pk):
    project = get_visible_project(request.user, pk)

    if request.method == "POST":
        form = IssueForm(request.POST, project=project)

        if form.is_valid():
            issue = form.save(commit=False)
            issue.project = project
            issue.reporter = request.user
            issue.save()

            messages.success(request, "Issue created successfully.")
            return redirect("issue_detail", pk=issue.pk)
    else:
        form = IssueForm(project=project)

    return render(request, "projects/issue_form.html", {
        "form": form,
        "project": project,
        "page_title": "Create issue",
    })


@login_required
def issue_detail(request, pk):
    issue = get_object_or_404(
        Issue.objects.select_related(
            "project", "reporter", "assignee"
        ),
        pk=pk,
    )

    get_visible_project(request.user, issue.project_id)

    return render(request, "projects/issue_detail.html", {
        "issue": issue,
        "can_edit": (
            can_manage_project(issue.project, request.user)
            or issue.reporter_id == request.user.pk
        ),
    })


@login_required
def issue_update(request, pk):
    issue = get_object_or_404(
        Issue.objects.select_related("project"),
        pk=pk,
    )

    get_visible_project(request.user, issue.project_id)

    can_edit = (
        can_manage_project(issue.project, request.user)
        or issue.reporter_id == request.user.pk
    )

    if not can_edit:
        return HttpResponseForbidden("You cannot edit this issue.")

    if request.method == "POST":
        form = IssueForm(
            request.POST,
            instance=issue,
            project=issue.project,
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Issue updated successfully.")
            return redirect("issue_detail", pk=issue.pk)
    else:
        form = IssueForm(instance=issue, project=issue.project)

    return render(request, "projects/issue_form.html", {
        "form": form,
        "project": issue.project,
        "page_title": "Edit issue",
    })


@login_required
@require_POST
def issue_delete(request, pk):
    issue = get_object_or_404(
        Issue.objects.select_related("project"),
        pk=pk,
    )

    get_visible_project(request.user, issue.project_id)

    can_delete = (
        can_manage_project(issue.project, request.user)
        or issue.reporter_id == request.user.pk
    )

    if not can_delete:
        return HttpResponseForbidden("You cannot delete this issue.")

    project_id = issue.project_id
    issue.delete()

    messages.success(request, "Issue deleted successfully.")
    return redirect("project_detail", pk=project_id)
