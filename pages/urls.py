from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("page1/", views.page1, name="page1"),
    path("page2/", views.page2, name="page2"),
    path("page3/", views.page3, name="page3"),
    path("staff-login/", views.staff_login, name="staff_login"),
    path("staff-logout/", views.staff_logout, name="staff_logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),
]