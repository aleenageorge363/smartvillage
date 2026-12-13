from django.urls import path
from . import views

urlpatterns = [
    path('apply/', views.apply_view, name='apply_certificate'),
    path('select/', views.select_view, name='select_certificate'),
    path('track/', views.track_view, name='track_certificate'),
    path('certificate/', views.view_certificate, name='view_certificate'),
    path('check/', views.check_application, name='check_application'),
]