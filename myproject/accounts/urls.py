from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('forgot-password/', views.forgot_password_view, name='forgot_password'),
    path('panchayath/', views.panchayath_dashboard, name='panchayath_dashboard'),
    path('hospital/', views.hospital_dashboard, name='hospital_dashboard'),
    path('citizen/', views.citizen_dashboard, name='citizen_dashboard'),
    path('workers/', views.workers_dashboard, name='workers_dashboard'),
    path('admin_dash/', views.admin_dashboard, name='admin_dashboard'),
    path('accounts/', views.manage_accounts, name='manage_accounts'),
    path('view_user/', views.view_user, name='view_user'),
    path('manage_portal/', views.manage_portal, name='manage_portal'),
]