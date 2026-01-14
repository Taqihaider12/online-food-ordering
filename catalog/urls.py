from django.urls import path
from . import views

urlpatterns = [
    path('', views.restaurant_list, name='restaurant_list'),
    path('owner/', views.owner_dashboard, name='owner_dashboard'),
    path('owner/restaurant/new/', views.restaurant_create, name='restaurant_create'),
    path('owner/restaurant/<int:restaurant_id>/dish/new/', views.dish_create, name='dish_create'),
    path('owner/restaurant/<int:restaurant_id>/menu/upload/', views.menu_image_upload, name='menu_image_upload'),
    path('restaurant/<int:restaurant_id>/', views.restaurant_detail, name='restaurant_detail'),
    path('restaurant/<int:restaurant_id>/review/', views.submit_review, name='submit_review'),
]
