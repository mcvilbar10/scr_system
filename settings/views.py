from django.http import HttpResponse
from django.shortcuts import render

# --- Plain text version ---
def dashboard_plain(request):
    return HttpResponse("Welcome to the Billing Dashboard!")

# --- Template version ---
def settings_home(request):
    return render(request, "settings/settings_home.html")

# Create your views here.
