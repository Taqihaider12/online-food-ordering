from django.db import models
from django.conf import settings
from catalog.models import Restaurant, Dish, Promotion


class Order(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_PLACED = 'placed'
    STATUS_DELIVERED = 'delivered'
    STATUS_CHOICES = [
        (STATUS_PENDING, 'Pending'),
        (STATUS_PLACED, 'Placed'),
        (STATUS_DELIVERED, 'Delivered'),
    ]

    customer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders')
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='orders')
    promotion = models.ForeignKey(Promotion, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    delivery_address = models.CharField(max_length=255, blank=True)
    estimated_delivery_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def total_amount(self):
        subtotal = sum(item.total_price() for item in self.items.all())
        if self.promotion and self.promotion.active:
            discount = subtotal * (self.promotion.discount_percent / 100)
            return subtotal - discount
        return subtotal

    def __str__(self):
        return f"Order {self.id}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    dish = models.ForeignKey(Dish, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)

    def total_price(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.dish.name} x {self.quantity}"
