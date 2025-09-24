from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('dreamres_life:applications')
    return render(request, 'accounts/login_page.html')

def signup_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm-password')

        if User.objects.filter(username=username).exists():
            error = "This email is already registered. Please use a different email or log in."
        elif password != confirm_password:
            error = "Passwords do not match."
        else:
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('dreamres_life:applications')

    return render(request, 'accounts/signup_page.html', {'error': error})

@login_required
def profile_view(request):
    return render(request, 'accounts/profile_page.html')

def signout_view(request):
    logout(request)
    return render(request, 'accounts/signout_page.html')
