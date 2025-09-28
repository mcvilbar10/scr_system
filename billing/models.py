from django.db import models
from django.utils import timezone

class Customer(models.Model):
    client_id = models.AutoField(primary_key=True, db_column="ClientID")
    name = models.CharField("Client/Company Name", max_length=100, db_column="Name")
    address = models.CharField("Address", max_length=150, db_column="Address")
    tin = models.CharField("TIN", max_length=12, db_column="TIN")
    contact_number = models.CharField("Contact Number", max_length=12, db_column="Contact Number")

    contact_lastname = models.CharField("Contact Lastname", max_length=75, db_column="Contact Lastname")
    contact_firstname = models.CharField("Contact Firstname", max_length=100, db_column="Contact Firstname")
    contact_middleinitial = models.CharField("Contact Middle Initial", max_length=1, blank=True, null=True, db_column="Contact MiddleInitial")
    contact_position = models.CharField("Contact Position", max_length=50, db_column="Contact Position")
    contact_cp_number = models.CharField("Contact CP Number", max_length=12, db_column="Contact CP number")
    contact_email = models.EmailField("Contact Email Address", max_length=50, db_column="Contact Email Address")

    date_created = models.DateTimeField("Date Created", default=timezone.now, db_column="DateCreated")
    user_create = models.CharField("Created By", max_length=30, db_column="UserCreate")
    date_updated = models.DateTimeField("Date Updated", auto_now=True, db_column="DateUpdated")
    user_update = models.CharField("Updated By", max_length=30, db_column="UserUpdate")

    class Meta:
        db_table = "customer"   # exact table name in MySQL
        verbose_name = "Customer"
        verbose_name_plural = "Customers"

    def __str__(self):
        return f"{self.name} ({self.client_id})"

