from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Project, ProjectMembership

User = get_user_model()


class ProjectManagementTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username="owner", password="Strong!Password7392")
        self.member = User.objects.create_user(username="member", password="Strong!Password7392")
        self.outsider = User.objects.create_user(username="outsider", password="Strong!Password7392")
        self.project = Project.objects.create(name="Harbor Website", description="Website work", owner=self.owner)
        self.client.force_login(self.owner)

    def test_owner_can_create_project(self):
        response = self.client.post(reverse("project_create"), {"name": "Mobile App", "description": "Android client"})
        project = Project.objects.get(name="Mobile App")
        self.assertRedirects(response, reverse("project_detail", args=[project.pk]))
        self.assertEqual(project.owner, self.owner)

    def test_project_list_only_shows_owned_and_joined_projects(self):
        Project.objects.create(name="Private project", owner=self.outsider)
        response = self.client.get(reverse("project_list"))
        self.assertContains(response, "Harbor Website")
        self.assertNotContains(response, "Private project")

    def test_member_can_view_project(self):
        ProjectMembership.objects.create(project=self.project, user=self.member)
        self.client.force_login(self.member)
        response = self.client.get(reverse("project_detail", args=[self.project.pk]))
        self.assertEqual(response.status_code, 200)

    def test_non_member_cannot_view_project(self):
        self.client.force_login(self.outsider)
        response = self.client.get(reverse("project_detail", args=[self.project.pk]))
        self.assertEqual(response.status_code, 404)

    def test_only_owner_can_edit_project(self):
        self.client.force_login(self.member)
        response = self.client.post(reverse("project_update", args=[self.project.pk]), {"name": "Changed", "description": ""})
        self.assertEqual(response.status_code, 403)
        self.project.refresh_from_db()
        self.assertEqual(self.project.name, "Harbor Website")

    def test_owner_can_edit_project(self):
        response = self.client.post(reverse("project_update", args=[self.project.pk]), {"name": "Updated Harbor", "description": "New description"})
        self.assertRedirects(response, reverse("project_detail", args=[self.project.pk]))
        self.project.refresh_from_db()
        self.assertEqual(self.project.name, "Updated Harbor")

    def test_owner_can_add_existing_user_as_member(self):
        response = self.client.post(reverse("member_add", args=[self.project.pk]), {"username": "member", "role": ProjectMembership.Role.MANAGER})
        self.assertRedirects(response, reverse("project_detail", args=[self.project.pk]))
        self.assertTrue(self.project.members.filter(pk=self.member.pk).exists())
        self.assertEqual(self.project.memberships.get(user=self.member).role, ProjectMembership.Role.MANAGER)

    def test_duplicate_member_is_rejected(self):
        ProjectMembership.objects.create(project=self.project, user=self.member)
        response = self.client.post(reverse("member_add", args=[self.project.pk]), {"username": "member", "role": ProjectMembership.Role.MEMBER})
        self.assertRedirects(response, reverse("project_detail", args=[self.project.pk]))
        self.assertEqual(self.project.memberships.filter(user=self.member).count(), 1)

    def test_only_owner_can_manage_members(self):
        self.client.force_login(self.member)
        response = self.client.post(reverse("member_add", args=[self.project.pk]), {"username": "outsider", "role": ProjectMembership.Role.MEMBER})
        self.assertEqual(response.status_code, 403)

    def test_owner_can_remove_member(self):
        ProjectMembership.objects.create(project=self.project, user=self.member)
        response = self.client.post(reverse("member_remove", args=[self.project.pk, self.member.pk]))
        self.assertRedirects(response, reverse("project_detail", args=[self.project.pk]))
        self.assertFalse(self.project.members.filter(pk=self.member.pk).exists())

    def test_only_owner_can_delete_project(self):
        self.client.force_login(self.outsider)
        response = self.client.post(reverse("project_delete", args=[self.project.pk]))
        self.assertEqual(response.status_code, 403)
        self.assertTrue(Project.objects.filter(pk=self.project.pk).exists())

    def test_owner_can_delete_project(self):
        response = self.client.post(reverse("project_delete", args=[self.project.pk]))
        self.assertRedirects(response, reverse("project_list"))
        self.assertFalse(Project.objects.filter(pk=self.project.pk).exists())

    def test_anonymous_user_is_redirected_from_project_list(self):
        self.client.logout()
        response = self.client.get(reverse("project_list"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('project_list')}")
