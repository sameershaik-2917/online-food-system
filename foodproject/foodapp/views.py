from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import FoodItem, Cart, Order


def home(request):
    foods = FoodItem.objects.all()
    return render(request, 'home.html', {'foods': foods})


def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {
                'error': 'Username already exists'
            })

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('signin')

    return render(request, 'signup.html')


def signin_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('home')

        return render(request, 'signin.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'signin.html')


def logout_view(request):
    logout(request)
    return redirect('signin')


@login_required(login_url='signin')
def add_to_cart(request, id):

    food = get_object_or_404(FoodItem, id=id)

    cart_item = Cart.objects.filter(
        user=request.user,
        food=food
    ).first()

    if cart_item:
        cart_item.quantity += 1
        cart_item.save()
    else:
        Cart.objects.create(
            user=request.user,
            food=food,
            quantity=1
        )

    return redirect('cart')


@login_required(login_url='signin')
def cart_view(request):

    cart_items = Cart.objects.filter(user=request.user)

    total = 0

    for item in cart_items:
        total += item.food.price * item.quantity

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })


@login_required(login_url='signin')
def increase_quantity(request, id):

    cart_item = get_object_or_404(
        Cart,
        id=id,
        user=request.user
    )

    cart_item.quantity += 1
    cart_item.save()

    return redirect('cart')


@login_required(login_url='signin')
def decrease_quantity(request, id):

    cart_item = get_object_or_404(
        Cart,
        id=id,
        user=request.user
    )

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()

    return redirect('cart')


@login_required(login_url='signin')
def remove_cart_item(request, id):

    cart_item = get_object_or_404(
        Cart,
        id=id,
        user=request.user
    )

    cart_item.delete()

    return redirect('cart')


@login_required(login_url='signin')
def order_now(request):

    cart_items = Cart.objects.filter(user=request.user)

    total_amount = 0

    for item in cart_items:

        item_total = item.food.price * item.quantity

        Order.objects.create(
            user=request.user,
            food=item.food,
            quantity=item.quantity,
            total_price=item_total,
            address='Default Address'
        )

        total_amount += item_total

    cart_items.delete()

    return render(request, 'order.html', {
        'total_amount': total_amount
    })