from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.shortcuts import get_object_or_404, render, redirect
from .models import Restaurant, Dish, FoodType, Review
from .forms import RestaurantForm, DishForm, MenuImageForm, ReviewForm


def home(request):
    restaurants = Restaurant.objects.filter(is_active=True).order_by('name')[:6]
    return render(request, 'catalog/home.html', {'restaurants': restaurants})


def restaurant_list(request):
    q = request.GET.get('q', '').strip()
    food_type_id = request.GET.get('food_type')
    restaurants = Restaurant.objects.filter(is_active=True)

    if q:
        restaurants = restaurants.filter(name__icontains=q)

    if food_type_id:
        restaurants = restaurants.filter(dishes__food_type_id=food_type_id).distinct()

    food_types = FoodType.objects.all().order_by('name')
    return render(request, 'catalog/restaurant_list.html', {
        'restaurants': restaurants,
        'food_types': food_types,
        'q': q,
        'food_type_id': food_type_id,
    })


def restaurant_detail(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id, is_active=True)
    dishes = restaurant.dishes.filter(is_available=True)
    reviews = restaurant.reviews.all().order_by('-created_at')
    avg_rating = reviews.aggregate(avg=Avg('rating'))['avg']
    review_form = ReviewForm()
    return render(request, 'catalog/restaurant_detail.html', {
        'restaurant': restaurant,
        'dishes': dishes,
        'reviews': reviews,
        'avg_rating': avg_rating,
        'review_form': review_form,
    })


@login_required
def submit_review(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.restaurant = restaurant
            review.customer = request.user
            review.save()
    return redirect('restaurant_detail', restaurant_id=restaurant.id)


@login_required
def owner_dashboard(request):
    if not request.user.is_owner() and not request.user.is_admin():
        return redirect('home')
    restaurants = request.user.restaurants.all()
    return render(request, 'catalog/owner_dashboard.html', {'restaurants': restaurants})


@login_required
def restaurant_create(request):
    if not request.user.is_owner() and not request.user.is_admin():
        return redirect('home')

    if request.method == 'POST':
        form = RestaurantForm(request.POST)
        if form.is_valid():
            restaurant = form.save(commit=False)
            restaurant.owner = request.user
            restaurant.save()
            return redirect('owner_dashboard')
    else:
        form = RestaurantForm()

    return render(request, 'catalog/restaurant_form.html', {'form': form})


@login_required
def dish_create(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    if restaurant.owner != request.user and not request.user.is_admin():
        return redirect('home')

    if request.method == 'POST':
        form = DishForm(request.POST, request.FILES)
        if form.is_valid():
            dish = form.save(commit=False)
            dish.restaurant = restaurant
            dish.save()
            return redirect('owner_dashboard')
    else:
        form = DishForm()

    return render(request, 'catalog/dish_form.html', {'form': form, 'restaurant': restaurant})


@login_required
def menu_image_upload(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    if restaurant.owner != request.user and not request.user.is_admin():
        return redirect('home')

    if request.method == 'POST':
        form = MenuImageForm(request.POST, request.FILES)
        if form.is_valid():
            menu = form.save(commit=False)
            menu.restaurant = restaurant
            menu.save()
            return redirect('owner_dashboard')
    else:
        form = MenuImageForm()

    return render(request, 'catalog/menu_image_form.html', {'form': form, 'restaurant': restaurant})
