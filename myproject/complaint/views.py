from django.shortcuts import render

# Create your views here.
def complaint_view(request):
    return render(request, 'citizen/complaint.html')

def track_view(request):
    return render(request, 'citizen/track_complaint.html')

def view_complaint(request):
    return render(request, 'panchayath/view_complaint.html')

def check_complaint(request):
    return render(request, 'panchayath/check_complaint.html')