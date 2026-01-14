from django import forms
from .models import Restaurant, Dish, MenuImage, Review


class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ('name', 'address', 'city', 'phone', 'description')


class DishForm(forms.ModelForm):
    class Meta:
        model = Dish
        fields = ('category', 'food_type', 'name', 'description', 'price', 'image', 'is_available')


class MenuImageForm(forms.ModelForm):
    class Meta:
        model = MenuImage
        fields = ('image',)


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ('rating', 'comment')
