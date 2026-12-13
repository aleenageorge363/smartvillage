from django.urls import path
from . import views

urlpatterns =[
    path('service/', views.service, name='request_service'),
    path('worker/', views.view_worker, name='view_worker'),
    path('request/', views.view_request, name='manage_request'),
    path('myworks/', views.view_works, name='my_works'),
    path('profile/', views.view_profile, name='profile'),
    path('editprofile/', views.editprofile, name='edit_profile'),
]