
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from projects.models import Issue, Project, ProjectMembership

User = get_user_model()


class RegistrationTests(TestCase):
    def test_registration_creates_user_and_logs_them_in(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "newuser",
                "email": "newuser@example.com",
                "password1": "Strong!Harbor7392",
                "password2": "Strong!Harbor7392",
            },
        )

        self.assertRedirects(response, reverse("dashboard"))
        self.assertTrue(User.objects.filter(username="newuser").exists())
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_registration_rejects_duplicate_email(self):
        User.objects.create_user(
            username="existing",
            email="taken@example.com",
            password="Existing!Password7392",
        )

        response = self.client.post(
            reverse("register"),
            {
                "username": "anotheruser",
                "email": "TAKEN@example.com",
                "password1": "Strong!Harbor7392",
                "password2": "Strong!Harbor7392",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "An account with this email already exists.")
        self.assertFalse(User.objects.filter(username="anotheruser").exists())


class AuthenticationFlowTests(TestCase):
    def setUp(self):
        self.password = "Strong!Harbor7392"
        self.user = User.objects.create_user(
            username="harboruser",
            email="harbor@example.com",
            password=self.password,
        )

    def test_login_with_valid_credentials(self):
        response = self.client.post(
            reverse("login"),
            {"username": self.user.username, "password": self.password},
        )
        self.assertRedirects(response, reverse("dashboard"))

    def test_login_rejects_invalid_credentials(self):
        response = self.client.post(
            reverse("login"),
            {"username": self.user.username, "password": "wrong-password"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_logout_uses_post_and_redirects_to_login(self):
        self.client.force_login(self.user)
        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("login"))

    def test_dashboard_requires_authentication(self):
        response = self.client.get(reverse("dashboard"))
        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('dashboard')}",
        )

    def test_authenticated_user_can_open_dashboard(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/dashboard.html")

    def test_home_redirects_authenticated_user_to_dashboard(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("home"))
        self.assertRedirects(response, reverse("dashboard"))


class DashboardStatisticsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="dashboarduser",
            email="dashboard@example.com",
            password="Strong!Harbor7392",
        )

        self.other_user = User.objects.create_user(
            username="otheruser",
            email="other@example.com",
            password="Strong!Harbor7392",
        )

        self.owned_project = Project.objects.create(
            name="Owned Project",
            owner=self.user,
        )

        self.member_project = Project.objects.create(
            name="Member Project",
            owner=self.other_user,
        )

        self.hidden_project = Project.objects.create(
            name="Other Project",
            owner=self.other_user,
        )

        ProjectMembership.objects.create(
            project=self.member_project,
            user=self.user,
            role=ProjectMembership.Role.MEMBER,
        )

        Issue.objects.create(
            project=self.owned_project,
            title="Open issue",
            reporter=self.user,
            status=Issue.Status.OPEN,
        )

        Issue.objects.create(
            project=self.owned_project,
            title="Resolved issue",
            reporter=self.user,
            status=Issue.Status.RESOLVED,
        )

        Issue.objects.create(
            project=self.member_project,
            title="In progress issue",
            reporter=self.user,
            status=Issue.Status.IN_PROGRESS,
        )

        Issue.objects.create(
            project=self.hidden_project,
            title="Hidden issue",
            reporter=self.other_user,
            status=Issue.Status.OPEN,
        )

    def test_dashboard_displays_correct_statistics(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["project_count"], 2)
        self.assertEqual(response.context["issue_count"], 3)
        self.assertEqual(response.context["open_count"], 1)
        self.assertEqual(response.context["resolved_count"], 1)

    def test_dashboard_excludes_unrelated_projects_and_issues(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.context["project_count"], 2)
        self.assertEqual(response.context["issue_count"], 3)

    def test_dashboard_statistics_are_zero_for_new_user(self):
        new_user = User.objects.create_user(
            username="emptyuser",
            email="empty@example.com",
            password="Strong!Harbor7392",
        )

        self.client.force_login(new_user)
        response = self.client.get(reverse("dashboard"))

        self.assertEqual(response.context["project_count"], 0)
        self.assertEqual(response.context["issue_count"], 0)
        self.assertEqual(response.context["open_count"], 0)
        self.assertEqual(response.context["resolved_count"], 0)
