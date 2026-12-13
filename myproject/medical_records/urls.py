from django.urls import path
from . import views

urlpatterns =[
    path('records/', views.manage_records, name='manage_records'),
    path('add_records/', views.add_records, name='add_records'),
    path('my_records/', views.my_records, name='my_records'),
    path('view_records/', views.view_records, name='view_records'),
]