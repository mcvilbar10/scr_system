from django.http import HttpResponse
from django.shortcuts import render

# --- Plain text version ---
def dashboard_plain(request):
    return HttpResponse("Welcome to the Billing Dashboard!")

# --- Template version ---
def payroll_home(request):
    return render(request, "payroll/payroll_home.html")
