from django.contrib.auth.forms import UserCreationForm,UserChangeForm
from .models import CustomUser

from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ("username", "email", "name")  # explicitly list the fields you want


class CustomUserChangeForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = ("username", "email", "name", "is_staff", "is_active")
