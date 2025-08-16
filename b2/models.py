from django.db import models

from django.contrib.auth.models import User
# Create your models here.
class Profile(models.Model):
    USER = 'USER'
    BARBER = 'BARBER'
    ROLE_CHOICES = [
        (USER, 'User'),
        (BARBER, 'Barber'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=USER)

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
class BarberShop(models.Model):
    DAYS_CHOICES = [
        ('mon', 'Monday'),
        ('tue', 'Tuesday'),
        ('wed', 'Wednesday'),
        ('thu', 'Thursday'),
        ('fri', 'Friday'),
        ('sat', 'Saturday'),
        ('sun', 'Sunday'),
    ]
    
    shop_name = models.CharField(max_length=100)
    shop_address = models.TextField()
    opening_time = models.TimeField()
    closing_time = models.TimeField()
    days_open = models.JSONField(default=list)  # Using JSONField to store a list of days
    shop_image = models.ImageField(upload_to='barber_shop/shop_images/')
    shop_interior_image = models.ImageField(upload_to='barber_shop/shop_interior_images/')
    shop_owner_image = models.ImageField(upload_to='barber_shop/shop_owner_images/')
    visiting_card_image = models.ImageField(upload_to='barber_shop/visiting_card_images/', blank=True, null=True)
    latitude = models.FloatField(validators=[MinValueValidator(-90), MaxValueValidator(90)], blank=True, null=True)
    longitude = models.FloatField(validators=[MinValueValidator(-180), MaxValueValidator(180)], blank=True, null=True)
    contact_number=models.IntegerField()
    owner_email = models.EmailField()  # Assuming you have the owner's email


    def __str__(self):
        return self.shop_name
from django.conf import settings
    
class Appointment(models.Model):
    shop = models.ForeignKey(BarberShop, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    customer_phone = models.CharField(max_length=15)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE) 

    def __str__(self):
        return f"Appointment for {self.customer_name} at {self.shop.shop_name}"
import random,string
class OTP(models.Model):
    otp_code = models.CharField(max_length=6)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def generate_otp(self):
        self.otp_code = ''.join(random.choices(string.digits, k=6))
        self.save()