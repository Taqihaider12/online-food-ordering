from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum, F
from django.shortcuts import get_object_or_404, redirect, render
from accounts.models import Notification
from catalog.models import Dish, Restaurant, Promotion
from .models import Order, OrderItem


@login_required
def add_to_order(request, dish_id):
    dish = get_object_or_404(Dish, id=dish_id, is_available=True)
    order, _ = Order.objects.get_or_create(
        customer=request.user,
        restaurant=dish.restaurant,
        status=Order.STATUS_PENDING,
    )
    item, created = OrderItem.objects.get_or_create(
        order=order,
        dish=dish,
        defaults={'unit_price': dish.price, 'quantity': 1},
    )
    if not created:
        item.quantity += 1
        item.save()
    return redirect('order_detail', order_id=order.id)


@login_required
def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    promotions = Promotion.objects.filter(active=True)
    return render(request, 'orders/order_detail.html', {'order': order, 'promotions': promotions})


@login_required
def apply_promotion(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    if request.method == 'POST':
        code = request.POST.get('code', '').strip()
        promo = Promotion.objects.filter(code__iexact=code, active=True).first()
        if promo:
            order.promotion = promo
            order.save()
    return redirect('order_detail', order_id=order.id)


@login_required
def place_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    if request.method == 'POST':
        delivery_address = request.POST.get('delivery_address', '').strip()
        order.delivery_address = delivery_address
        order.status = Order.STATUS_PLACED
        order.save()
        Notification.objects.create(
            user=request.user,
            message=f"Order {order.id} placed. Estimated delivery {order.estimated_delivery_minutes} mins.",
        )
        return redirect('my_orders')
    return render(request, 'orders/place_order.html', {'order': order})


@login_required
def my_orders(request):
    orders = request.user.orders.all().order_by('-created_at')
    return render(request, 'orders/my_orders.html', {'orders': orders})


@login_required
def owner_orders(request):
    if not request.user.is_owner() and not request.user.is_admin():
        return redirect('home')

    restaurants = Restaurant.objects.filter(owner=request.user)
    status = request.GET.get('status', '')
    orders = Order.objects.filter(restaurant__in=restaurants).order_by('-created_at')
    if status:
        orders = orders.filter(status=status)

    return render(request, 'orders/owner_orders.html', {'orders': orders, 'status': status})


@login_required
def admin_report(request):
    if not request.user.is_admin():
        return redirect('home')

    totals = Order.objects.filter(status=Order.STATUS_DELIVERED).aggregate(
        total_delivered=Count('id'),
        gross_revenue=Sum(F('items__quantity') * F('items__unit_price')),
    )
    if totals['gross_revenue'] is None:
        totals['gross_revenue'] = 0
    by_status = {
        status: Order.objects.filter(status=status).count()
        for status, _ in Order.STATUS_CHOICES
    }
    top_restaurants = (
        Restaurant.objects.filter(orders__status=Order.STATUS_DELIVERED)
        .annotate(order_count=Count('orders', distinct=True))
        .annotate(revenue=Sum(F('orders__items__quantity') * F('orders__items__unit_price')))
        .order_by('-revenue')[:5]
    )
    popular_dishes = (
        Dish.objects.filter(orderitem__order__status=Order.STATUS_DELIVERED)
        .annotate(total_sold=Sum('orderitem__quantity'))
        .order_by('-total_sold')[:5]
    )
    return render(request, 'orders/admin_report.html', {
        'totals': totals,
        'by_status': by_status,
        'top_restaurants': top_restaurants,
        'popular_dishes': popular_dishes,
    })
