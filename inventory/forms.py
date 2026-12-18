
from django import forms
from .models import InventoryRecord


class InventoryRecordForm(forms.ModelForm):

    class Meta:
        model = InventoryRecord
        fields = ["sku", "name", "quantity", "warehouse", "role"]

        widgets = {
            "sku": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter SKU"
            }),
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter product name"
            }),
            "quantity": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "0",
                "placeholder": "Enter quantity"
            }),
            "warehouse": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter warehouse"
            }),
            "role": forms.Select(attrs={
                "class": "form-select"
            }),
        }

    def clean_sku(self):
        sku = self.cleaned_data["sku"].strip()

        if not sku:
            raise forms.ValidationError("SKU is required.")

        return sku

    def clean_name(self):
        name = self.cleaned_data["name"].strip()

        if not name:
            raise forms.ValidationError("Product name is required.")

        return name

    def clean_quantity(self):
        quantity = self.cleaned_data["quantity"]

        if quantity < 0:
            raise forms.ValidationError(
                "Quantity must be greater than or equal to 0."
            )

        return quantity

    def clean_warehouse(self):
        warehouse = self.cleaned_data["warehouse"].strip()

        if not warehouse:
            raise forms.ValidationError("Warehouse is required.")

        return warehouse
