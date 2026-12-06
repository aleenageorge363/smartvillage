from django.shortcuts import render


# Create your views here.
def login_view(request):
    return render(request, 'login.html')

def register_view(request):
    return render(request, 'register.html')

def forgot_password_view(request):
    return render(request, 'forgot_password.html')