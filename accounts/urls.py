from django.urls import path
from .views import register_customer, register_owner, login_view, logout_view, notifications

urlpatterns = [
    path('register/customer/', register_customer, name='register_customer'),
    path('register/owner/', register_owner, name='register_owner'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('notifications/', notifications, name='notifications'),
]
