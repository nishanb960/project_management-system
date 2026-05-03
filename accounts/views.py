from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from .models import User

def register(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password != confirm_password:
            messages.error(request, "Passwords don't match")
            return redirect('accounts:register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('accounts:register')
        
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name')
        )
        
        login(request, user)
        messages.success(request, "Registration successful!")
        return redirect('workspaces:dashboard')
    
    return render(request, 'accounts/register.html')