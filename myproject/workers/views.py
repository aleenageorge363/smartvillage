from django.shortcuts import render

# Create your views here.
def service(request):
    return render(request, 'citizen/request_service.html')

def view_worker(request):
    return render(request, 'citizen/view_worker.html')


def view_request(request):
    return render(request, 'workers/manage_request.html')

def view_works(request):
    return render(request, 'workers/my_works.html')

def view_profile(request):
    return render(request, 'workers/profile.html')

def editprofile(request):
    return render(request, 'workers/edit_profile.html')