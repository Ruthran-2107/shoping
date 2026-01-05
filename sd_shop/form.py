from django.contrib.auth.forms import UserCreationForm
from .models import User
from django import forms

class customsUserform(UserCreationForm):
    username=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control' ,'placeholder':'Enter username'}))
    email=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control' ,'placeholder':'Enter email'}))
    password1=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control' ,'placeholder':'Enter password'}))
    password2=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control' ,'placeholder':'Enter confirm password'}))
    class meta:
        model=User
        fields=['username','email','password1','password2']