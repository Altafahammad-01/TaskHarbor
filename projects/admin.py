from django.contrib import admin

from .models import Project, ProjectMembership


class ProjectMembershipInline(admin.TabularInline):
    model = ProjectMembership
    extra = 0


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "created_at", "updated_at")
    search_fields = ("name", "description", "owner__username")
    inlines = (ProjectMembershipInline,)


@admin.register(ProjectMembership)
class ProjectMembershipAdmin(admin.ModelAdmin):
    list_display = ("project", "user", "role", "joined_at")
    list_filter = ("role",)
    search_fields = ("project__name", "user__username")


from .models import Issue, Project, ProjectMembership


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = (
        "title", "project", "reporter",
        "assignee", "priority", "status"
    )
    list_filter = ("priority", "status")
    search_fields = ("title", "description")