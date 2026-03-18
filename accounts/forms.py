from django import forms
from . models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm, PasswordResetForm, SetPasswordForm

class RegisterForm(UserCreationForm):
    username = forms.CharField(label='Full-Name', required=True, widget=forms.TextInput(attrs={'class':'form-control'}))
    email = forms.EmailField(label='Email', required=True, widget=forms.EmailInput(attrs={'class':'form-control'}))
    role = forms.ChoiceField(label='Select-Role', required=True, choices=User.ROLE_CHOICES, widget=forms.Select(attrs={'class':'form-control'}))
    password1 = forms.CharField(label='Password', required=True, widget=forms.PasswordInput(attrs={'class':'form-control'}))
    password2 = forms.CharField(label='Confirm-Password', required=True, widget=forms.PasswordInput(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'password1', 'password2']


class LoginForm(AuthenticationForm):
    username = forms.CharField(label='Email', required=True, widget=forms.EmailInput(attrs={'class':'form-control'}))
    password = forms.CharField(label='Password', required=True, widget=forms.PasswordInput(attrs={'class':'form-control'}))

    def clean(self):
        email = self.cleaned_data['username']
        password = self.cleaned_data['password']

        if email and password:
            try:
                user = User.objects.get(email=email)
                self.cleaned_data['username'] = user.username
            except User.DoesNotExist:
                raise forms.ValidationError("Invalid Email And Password")
            
        return super().clean()
    
class ChangePasswordForm(PasswordChangeForm):
    old_password = forms.CharField(label='Old-Password', required=True, widget=forms.PasswordInput(attrs={'class':'form-control'}))
    new_password1 = forms.CharField(label='New-Password', widget=forms.PasswordInput(attrs={'class':'form-control'}))
    new_password2 = forms.CharField(label='Confirm-Password', widget=forms.PasswordInput(attrs={'class':'form-control'}))

class ResetPasswordForm(PasswordResetForm):
    email = forms.EmailField(label='Email', required=True, widget=forms.EmailInput(attrs={'class':'form-control'}))

class ResetPasswordConfirmForm(SetPasswordForm):
    new_password1 = forms.CharField(label='New-Password', required=True, widget=forms.PasswordInput(attrs={'class':'form-control'}))
    new_password2 = forms.CharField(label='Confirm-Password', required=True, widget=forms.PasswordInput(attrs={'class':'form-control'}))

    
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['full_name', 'phone', 'bio']

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter full name'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write your bio...'
            }),
        }