from django.urls import path
from . import views

urlpatterns =[
    path('booking/', views.booking, name='booking'),
    path('healthcare/', views.view_healthcare, name='view_healthcare'),
    path('my_appointments/', views.view_appointments, name='my_appointments'),
    path('viewdoctor/', views.manage_doctor, name='manage_doctor'),
    path('editdoctor/', views.edit_doctor, name='editdoctor'),
    path('manage_booking/', views.manage_booking, name='manage_booking'),
    path('add_events/', views.add_events, name='add_events'),
    path('manage_events/', views.manage_events, name='manage_events'),
]