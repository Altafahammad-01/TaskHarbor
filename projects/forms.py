
from django import forms
from django.contrib.auth import get_user_model

from .models import Issue, Project, ProjectMembership

User = get_user_model()


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ("name", "description")
        widgets = {
            "name": forms.TextInput(
                attrs={"placeholder": "e.g. Website Redesign"}
            ),
            "description": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": "What is this project about?",
                }
            ),
        }


class AddMemberForm(forms.Form):
    username = forms.CharField(max_length=150, label="Username")
    role = forms.ChoiceField(choices=ProjectMembership.Role.choices)

    def __init__(self, *args, **kwargs):
        self.project = kwargs.pop("project")
        super().__init__(*args, **kwargs)

    def clean_username(self):
        username = self.cleaned_data["username"].strip()

        try:
            user = User.objects.get(username__iexact=username)
        except User.DoesNotExist:
            raise forms.ValidationError(
                "No user with that username was found."
            )

        if user == self.project.owner:
            raise forms.ValidationError(
                "The project owner already has full access."
            )

        if self.project.members.filter(pk=user.pk).exists():
            raise forms.ValidationError(
                "This user is already a project member."
            )

        self.cleaned_data["member_user"] = user
        return username

    def save(self):
        return ProjectMembership.objects.create(
            project=self.project,
            user=self.cleaned_data["member_user"],
            role=self.cleaned_data["role"],
        )


class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = (
            "title",
            "description",
            "assignee",
            "priority",
            "status",
        )
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "Enter issue title"}
            ),
            "description": forms.Textarea(
                attrs={"rows": 5, "placeholder": "Describe the issue"}
            ),
        }

    def __init__(self, *args, project, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["assignee"].queryset = (
            User.objects.filter(
                pk=project.owner_id
            ) | project.members.all()
        ).distinct()

        self.fields["assignee"].required = False
