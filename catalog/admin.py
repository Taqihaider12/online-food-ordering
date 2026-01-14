from django.contrib import admin
from .models import Category, FoodType, Restaurant, Dish, MenuImage, Review, Promotion

admin.site.register(Category)
admin.site.register(FoodType)
admin.site.register(Restaurant)
admin.site.register(Dish)
admin.site.register(MenuImage)
admin.site.register(Review)
admin.site.register(Promotion)
