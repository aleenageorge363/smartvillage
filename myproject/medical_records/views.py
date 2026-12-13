from django.shortcuts import render

# Create your views here.
def manage_records(request):
    return render(request, 'healthcenter/manage_records.html')

def add_records(request):
    return render(request, 'healthcenter/add_records.html')

def my_records(request):
    return render(request, 'citizen/my_records.html')

def view_records(request):
    return render(request, 'citizen/view_records.html')
