
from django.urls import path

from . import views

urlpatterns = [
    path("projects/", views.project_list, name="project_list"),
    path("projects/create/", views.project_create, name="project_create"),
    path("projects/<int:pk>/", views.project_detail, name="project_detail"),
    path("projects/<int:pk>/edit/", views.project_update, name="project_update"),
    path("projects/<int:pk>/delete/", views.project_delete, name="project_delete"),
    path("projects/<int:pk>/members/add/", views.member_add, name="member_add"),
    path("projects/<int:pk>/members/<int:user_id>/remove/", views.member_remove, name="member_remove"),

    # Issue routes
    path("projects/<int:pk>/issues/create/", views.issue_create, name="issue_create"),
    path("issues/<int:pk>/", views.issue_detail, name="issue_detail"),
    path("issues/<int:pk>/edit/", views.issue_update, name="issue_update"),
    path("issues/<int:pk>/delete/", views.issue_delete, name="issue_delete"),
]
