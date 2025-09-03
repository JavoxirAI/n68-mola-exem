from django.shortcuts import render

def login_view(request):
    return render(request, 'auths/login.html')

def dashboard_view(request):
    return render(request, 'auths/dashboard.html')