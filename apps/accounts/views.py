from django.shortcuts import render
from django.http import HttpResponse

def login_view(request):
    return render(request, 'accounts/login.html')

def register_view(request):
    return render(request, 'accounts/register.html')

def logout_view(request):
    from django.contrib.auth import logout
    from django.shortcuts import redirect
    logout(request)
    return redirect('/')

def profile_view(request):
    return render(request, 'accounts/profile.html')