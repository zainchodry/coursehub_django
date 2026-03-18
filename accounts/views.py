from django.shortcuts import render, redirect
from . models import *
from . forms import *
from django.contrib import messages
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required

def register(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account Were Created Successfully")
            return redirect('login')
    return render(request, 'accounts/register.html', {"form":form})

def profile_view(request):
    profile = request.user.profile
    form = ProfileForm(instance=profile)
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile Were Updated Successfully")
            return redirect('profile')
        
    return render(request, 'accounts/profile.html', {"form":form})

def logout(request):
    auth_logout(request)
    messages.success(request, "You Logout Successfully")
    return redirect("login")

@login_required
def change_password(request):
    form = PasswordChangeForm(user = request.user)
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Password Were Changed Successfully")
            return redirect('profile')
        
    return render(request, "accounts/change_password.html", {"form":form})