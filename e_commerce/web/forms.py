from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
# from .models import Product

class CustomUserCreationForm(UserCreationForm):
    """ A custom user creation form adding email, first name, last name. """
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'first_name', 'last_name')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make email required
        if 'email' in self.fields:
            self.fields['email'].required = True
        # Add placeholders for better UX
        placeholders = {
            'username': 'Username',
            'email': 'Email Address',
            'first_name': 'First Name (Optional)',
            'last_name': 'Last Name (Optional)',
            # Note: Password fields get placeholders from UserCreationForm itself
        }
        for field_name, placeholder_text in placeholders.items():
            if field_name in self.fields:
                self.fields[field_name].widget.attrs.update({'placeholder': placeholder_text})
        # Make first/last name not required explicitly (they are optional by default on User model)
        if 'first_name' in self.fields:
            self.fields['first_name'].required = False
        if 'last_name' in self.fields:
            self.fields['last_name'].required = False


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
    