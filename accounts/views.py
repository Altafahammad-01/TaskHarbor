
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import redirect, render

from projects.models import Issue, Project
from .forms import RegistrationForm


def home(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    return redirect("login")


def register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your TaskHarbor account is ready.")
            return redirect("dashboard")
    else:
        form = RegistrationForm()

    return render(request, "accounts/register.html", {"form": form})


@login_required
def dashboard(request):
    projects = Project.objects.filter(
        Q(owner=request.user) | Q(members=request.user)
    ).distinct()

    issues = Issue.objects.filter(project__in=projects)

    context = {
        "project_count": projects.count(),
        "issue_count": issues.count(),
        "open_count": issues.filter(status=Issue.Status.OPEN).count(),
        "resolved_count": issues.filter(status=Issue.Status.RESOLVED).count(),
    }

    return render(request, "accounts/dashboard.html", context)
    