from django.shortcuts import render


# Create your views here.
def home_view(request):
    return render(request, 'accounts/home.html')

def login_view(request):
    return render(request, 'accounts/login.html')

def register_view(request):
    return render(request, 'accounts/register.html')

def forgot_password_view(request):
    return render(request, 'accounts/forgot_password.html')

def panchayath_dashboard(request):
    return render(request, 'panchayath/dashboard.html')

def hospital_dashboard(request):
    return render(request, 'hospital/dashboard.html')

def citizen_dashboard(request):
    return render(request, 'citizen/dashboard.html')

def workers_dashboard(request):
    return render(request, 'workers/dashboard.html')

def admin_dashboard(request):
    return render(request, 'admin/dashboard.html')

def manage_accounts(request):
    return render(request, 'admin/manage_accounts.html')

def view_user(request):
    return render(request, 'admin/view_user.html')

def manage_portal(request):
    return render(request, 'admin/manage_portal.html')


