from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class CustomerRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'phone', 'address')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.ROLE_CUSTOMER
        if commit:
            user.save()
        return user


class OwnerRegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'phone', 'address')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = User.ROLE_OWNER
        if commit:
            user.save()
        return user
