from django.urls import path
from . import views

urlpatterns = [
    path('add/<int:dish_id>/', views.add_to_order, name='add_to_order'),
    path('<int:order_id>/', views.order_detail, name='order_detail'),
    path('<int:order_id>/apply-promo/', views.apply_promotion, name='apply_promotion'),
    path('<int:order_id>/place/', views.place_order, name='place_order'),
    path('my/', views.my_orders, name='my_orders'),
    path('owner/', views.owner_orders, name='owner_orders'),
    path('admin/report/', views.admin_report, name='admin_report'),
]
