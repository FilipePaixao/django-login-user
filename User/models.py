from django import forms
from django.db import models


class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)

    def __str__(self):
        return self.email


class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(min_length=5, widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["name", "email", "password"]


class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
