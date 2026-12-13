from django.urls import path
from . import views

urlpatterns=[
    path('info/', views.info_view, name='view_publicinfo'),
    path('details/', views.details_view, name='view_infodetails'),
    path('add/', views.add_info, name='add_publicinfo'),
    path('manage/', views.manage_info, name='manage_publicinfo'),
]