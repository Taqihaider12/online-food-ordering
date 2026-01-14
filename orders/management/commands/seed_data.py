import random
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction

from accounts.models import Notification
from catalog.models import Category, FoodType, Restaurant, Dish, Review, Promotion
from media_library.models import Book, Video
from orders.models import Order, OrderItem


class Command(BaseCommand):
    help = "Seed sample data for the Online Food Ordering System."

    def add_arguments(self, parser):
        parser.add_argument('--customers', type=int, default=5)
        parser.add_argument('--owners', type=int, default=2)

    @transaction.atomic
    def handle(self, *args, **options):
        user_model = get_user_model()

        owners = []
        customers = []

        for i in range(1, options['owners'] + 1):
            owner, _ = user_model.objects.get_or_create(
                username=f"owner{i}",
                defaults={
                    'email': f"owner{i}@example.com",
                    'role': user_model.ROLE_OWNER,
                },
            )
            owner.set_password('password123')
            owner.save()
            owners.append(owner)

        for i in range(1, options['customers'] + 1):
            customer, _ = user_model.objects.get_or_create(
                username=f"customer{i}",
                defaults={
                    'email': f"customer{i}@example.com",
                    'role': user_model.ROLE_CUSTOMER,
                },
            )
            customer.set_password('password123')
            customer.save()
            customers.append(customer)

        categories = []
        for name in ['Starters', 'Main Course', 'Desserts', 'Drinks']:
            category, _ = Category.objects.get_or_create(name=name)
            categories.append(category)

        food_types = []
        for name in ['Veg', 'Non-Veg']:
            ft, _ = FoodType.objects.get_or_create(name=name)
            food_types.append(ft)

        Promotion.objects.get_or_create(code='WELCOME10', defaults={'discount_percent': 10})
        Promotion.objects.get_or_create(code='SAVE20', defaults={'discount_percent': 20})

        restaurants = []
        for idx, owner in enumerate(owners, start=1):
            restaurant, _ = Restaurant.objects.get_or_create(
                owner=owner,
                name=f"Tasty Corner {idx}",
                defaults={
                    'address': f"{idx} Market Street",
                    'city': 'Metro City',
                    'phone': f"555-010{idx}",
                    'description': 'A cozy place with a diverse menu.',
                },
            )
            restaurants.append(restaurant)

        dishes = []
        for restaurant in restaurants:
            for i in range(1, 6):
                dish, _ = Dish.objects.get_or_create(
                    restaurant=restaurant,
                    name=f"Dish {i} - {restaurant.name}",
                    defaults={
                        'description': 'House special dish.',
                        'price': Decimal('4.99') + i,
                        'category': random.choice(categories),
                        'food_type': random.choice(food_types),
                    },
                )
                dishes.append(dish)

        for restaurant in restaurants:
            for customer in customers[:3]:
                Review.objects.get_or_create(
                    restaurant=restaurant,
                    customer=customer,
                    defaults={
                        'rating': random.randint(3, 5),
                        'comment': 'Great service and tasty food.',
                    },
                )

        for i in range(1, 4):
            Book.objects.get_or_create(
                title=f"Sample Book {i}",
                defaults={
                    'author': 'Food Writer',
                    'content': 'This is sample content for online reading.',
                },
            )
            Video.objects.get_or_create(
                title=f"Sample Video {i}",
                defaults={
                    'url': 'https://example.com/video',
                    'description': 'Sample cooking video.',
                },
            )

        for customer in customers:
            restaurant = random.choice(restaurants)
            order = Order.objects.create(
                customer=customer,
                restaurant=restaurant,
                status=random.choice([Order.STATUS_PLACED, Order.STATUS_DELIVERED]),
                delivery_address='123 Sample Lane',
                estimated_delivery_minutes=random.choice([25, 30, 40]),
            )
            for dish in random.sample(dishes, k=3):
                OrderItem.objects.create(
                    order=order,
                    dish=dish,
                    quantity=random.randint(1, 3),
                    unit_price=dish.price,
                )
            Notification.objects.get_or_create(
                user=customer,
                message=f"Order {order.id} status: {order.status}",
            )

        self.stdout.write(self.style.SUCCESS('Sample data seeded successfully.'))
