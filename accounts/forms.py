# accounts/forms.py

from django.contrib.auth.forms import UserCreationForm
from .models import User

class CustomUserCreationForm(UserCreationForm):
    """
    A custom form for creating new users that uses our custom User model.
    """
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username',) # You can add other fields like 'email' here if you want
