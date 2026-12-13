from django.shortcuts import render

# Create your views here.
def view_healthcare(request):
    return render(request, 'citizen/view_healthcare.html')

def booking(request):
    return render(request, 'citizen/booking.html')

def view_appointments(request):
    return render(request, 'citizen/my_appointments.html')

def manage_doctor(request):
    return render(request, 'healthcenter/manage_doctor.html')

def edit_doctor(request):
    return render(request, 'healthcenter/editdoctor.html')

def manage_booking(request):
    return render(request, 'healthcenter/manage_booking.html')

def add_events(request):
    return render(request, 'healthcenter/add_events.html')

def manage_events(request):
    return render(request, 'healthcenter/manage_events.html')