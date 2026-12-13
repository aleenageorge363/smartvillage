from django.urls import path
from . import views

urlpatterns = [
    path('complaint/', views.complaint_view, name='complaint'),
    path('trackcomplaint/', views.track_view, name='track_complaint'),
    path('viewcomplaint/', views.view_complaint, name='view_complaint'),
    path('checkcomplaint/', views.check_complaint, name='check_complaint'),
]