from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    details=data={'data': [
        {'name' : 'Anu',
        'number':1,
        'phno' :1234},
        {'name' : 'Amy',
        'number':2
        }
    ]}
    return render(request,'index.html',details)