from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


# FOOD ITEMS

class FoodItem(models.Model):

    CATEGORY_CHOICES = (
        ('Pizza', 'Pizza'),
        ('Burger', 'Burger'),
        ('Biryani', 'Biryani'),
        ('Drinks', 'Drinks'),
        ('Dessert', 'Dessert'),
    )

    name = models.CharField(max_length=100)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='Pizza'
    )

    description = models.TextField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    image = models.ImageField(
        upload_to='food_images/'
    )

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(
        default=timezone.now
    )

    def __str__(self):
        return self.name


# CART

class Cart(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    food = models.ForeignKey(
        FoodItem,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    added_at = models.DateTimeField(
        default=timezone.now
    )

    def total_price(self):
        return self.food.price * self.quantity

    def __str__(self):
        return f"{self.user.username} - {self.food.name}"


# ORDERS

class Order(models.Model):

    PAYMENT_CHOICES = (
        ('COD', 'Cash On Delivery'),
        ('ONLINE', 'Online Payment'),
    )

    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Preparing', 'Preparing'),
        ('Out for Delivery', 'Out for Delivery'),
        ('Delivered', 'Delivered'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    food = models.ForeignKey(
        FoodItem,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    address = models.TextField()

    phone = models.CharField(
        max_length=15,
        default='0000000000'
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES,
        default='COD'
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    ordered_at = models.DateTimeField(
        default=timezone.now
    )

    def __str__(self):
        return f"{self.user.username} - {self.food.name}"