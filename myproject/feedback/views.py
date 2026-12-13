from django.shortcuts import render

# Create your views here.
def view_feedback(request):
    return render(request, 'workers/feedback.html')

def submit_feedback(request):
    return render(request, 'citizen/submit_feedback.html')

def given_feedback(request):
    return render(request, 'citizen/view_feedback.html')
