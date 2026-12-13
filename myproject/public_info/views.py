from django.shortcuts import render

# Create your views here.
def info_view(request):
    return render(request, 'citizen/view_publicinfo.html')

def details_view(request):
    return render(request, 'citizen/view_infodetails.html')

def add_info(request):
    return render(request, 'panchayath/add_publicinfo.html')

def manage_info(request):
    return render(request, 'panchayath/manage_publicinfo.html')