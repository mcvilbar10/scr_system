from django import forms
from .models import Customer

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            "name",
            "address",
            "tin",
            "contact_number",
            "contact_lastname",
            "contact_firstname",
            "contact_middleinitial",
            "contact_position",
            "contact_cp_number",
            "contact_email",
            "user_create",
            "user_update",
        ]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "address": forms.TextInput(attrs={"class": "form-control"}),
            "tin": forms.TextInput(attrs={"class": "form-control"}),
            "contact_number": forms.TextInput(attrs={"class": "form-control"}),
            "contact_lastname": forms.TextInput(attrs={"class": "form-control"}),
            "contact_firstname": forms.TextInput(attrs={"class": "form-control"}),
            "contact_middleinitial": forms.TextInput(attrs={"class": "form-control"}),
            "contact_position": forms.TextInput(attrs={"class": "form-control"}),
            "contact_cp_number": forms.TextInput(attrs={"class": "form-control"}),
            "contact_email": forms.EmailInput(attrs={"class": "form-control"}),
            "user_create": forms.TextInput(attrs={"class": "form-control"}),
            "user_update": forms.TextInput(attrs={"class": "form-control"}),
        }
