from django.http import HttpResponse
from django.shortcuts import render

# --- Plain text version ---
def dashboard_plain(request):
    return HttpResponse("Welcome to the Billing Dashboard!")

# --- Template version ---
def billing_home(request):
    return render(request, "billing/billing_home.html")

def manage_customers(request):
    return render(request, "billing/customers/manage_customers.html")

def manage_contracts(request):
    return render(request, "billing/contracts/manage_contracts.html")

def manage_invoices(request):
    return render(request, "billing/invoices/manage_invoices.html")

def manage_services(request):
    return render(request, "billing/services/manage_services.html")

def manage_payments(request):
    return render(request, "billing/payments/manage_payments.html")

def generate_bills(request):
    return render(request, "billing/generate_bills/generate_bills.html")

# Manage Customers Views

from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer
from .forms import CustomerForm

def add_customer(request):
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("billing:customers")
    else:
        form = CustomerForm()
    return render(request, "billing/customers/customer_form.html", {"form": form, "title": "Add Customer"})

# Edit Customer
def edit_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect("billing:customers")
    else:
        form = CustomerForm(instance=customer)
    return render(request, "billing/customer_form.html", {"form": form, "title": "Edit Customer"})
#Delete Customers

def delete_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == "POST":
        customer.delete()
        return redirect("billing:customers")
    return render(request, "billing/customers/customer_confirm_delete.html", {"customer": customer})


# Printing customers to PDF
from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from .models import Customer

def print_customers(request):
    # Create the HttpResponse object with PDF headers
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'inline; filename="customer_report.pdf"'

    # Create PDF object
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    # Title
    p.setFont("Helvetica-Bold", 16)
    p.drawCentredString(width / 2, height - 50, "Customer Report")

    # Table headers
    y = height - 100
    p.setFont("Helvetica-Bold", 10)
    headers = ["ID", "Name", "TIN", "Contact", "Email"]
    x_positions = [50, 100, 300, 400, 500]

    for i, header in enumerate(headers):
        p.drawString(x_positions[i], y, header)

    # Table content
    y -= 20
    p.setFont("Helvetica", 9)
    customers = Customer.objects.all()

    for customer in customers:
        if y < 50:  # New page if too low
            p.showPage()
            y = height - 50

        p.drawString(x_positions[0], y, str(customer.id))
        p.drawString(x_positions[1], y, customer.name[:25])
        p.drawString(x_positions[2], y, customer.tin or "")
        p.drawString(x_positions[3], y, customer.contact_number or "")
        p.drawString(x_positions[4], y, customer.contact_email or "")
        y -= 15

    p.showPage()
    p.save()
    return response
