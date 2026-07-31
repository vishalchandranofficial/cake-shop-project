from django import forms
from .models import Order


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer_name', 'cake_type', 'delivery_date', 'phone']
        widgets = {
            'customer_name': forms.TextInput(attrs={'placeholder': 'Enter customer name'}),
            'cake_type': forms.TextInput(attrs={'placeholder': 'Enter cake type'}),
            'delivery_date': forms.TextInput(attrs={'placeholder': 'e.g. 2026-08-15', 'type': 'date'}),
            'phone': forms.TextInput(attrs={'placeholder': 'Enter phone number'}),
        }
