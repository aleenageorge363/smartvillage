from django.shortcuts import render

# Create your views here.
def apply_view(request):
    return render(request, 'citizen/apply_certificate.html')

def select_view(request):
    return render(request, 'citizen/select_certificate.html')

def track_view(request):
    return render(request, 'citizen/track_certificate.html')

def view_certificate(request):
    return render(request, 'panchayath/view_certificate.html')

def check_application(request):
    return render(request, 'panchayath/check_application.html')

