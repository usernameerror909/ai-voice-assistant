from django.urls import path
from .views import home, about_view, signup_view, login_view, admin_signup_view, dashboard_view, ai_page_view, profile_view, edit_profile_view, download_users_csv, logout_view

urlpatterns = [
    path("", home, name="home"),
    path("about/", about_view, name="about"),
    path("signup/", signup_view, name="signup"),
    path("admin-signup/", admin_signup_view, name="admin_signup"),
    path("login/", login_view, name="login"),
    path("dashboard/", dashboard_view, name="dashboard"),
    path("profile/", profile_view, name="profile"),
    path("profile/edit/", edit_profile_view, name="edit_profile"),
    path("download-users-csv/", download_users_csv, name="download_users_csv"),
    path("ai-page/", ai_page_view, name="ai_page"),
    path("logout/", logout_view, name="logout"),
]