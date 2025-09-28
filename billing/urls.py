from django.urls import path
from . import views

app_name = "billing" 

urlpatterns = [
    path("", views.billing_home, name="billing_home"),
    path("customers/", views.manage_customers, name="manage_customers"),
    path("contracts/", views.manage_contracts, name="manage_contracts"),
    path("invoices/", views.manage_invoices, name="manage_invoices"),
    path("services/", views.manage_services, name="manage_services"),
    path("payments/", views.manage_payments, name="manage_payments"),
    path("generate-bills/", views.generate_bills, name="generate_bills"),
    path("customers/add/", views.add_customer, name="add_customer"),
    path("customers/<int:pk>/edit/", views.edit_customer, name="edit_customer"),
    path("customers/<int:pk>/delete/", views.delete_customer, name="delete_customer"),
    path("customers/print/", views.print_customers, name="print_customers"),
]