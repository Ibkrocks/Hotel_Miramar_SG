from django import forms
from .models import Customer # Import your Customers model

class UpdateProfileForm(forms.ModelForm):
    class Meta:
        model = Customer # Use your Customers model here
        fields = ['username', 'first_name', 'last_name', 'email']  # Update allowed fields
