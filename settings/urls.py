from django.urls import path
from . import views

urlpatterns = [
    path("", views.settings_home, name="settings_home"),  # <-- root of billing
    path("dashboard/", views.dashboard_plain, name="dashboard_plain_alt"),
]