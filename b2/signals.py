from django.db.models.signals import post_save
from django.dispatch import receiver

from b2.views import send_appointment_email
from .models import Appointment

@receiver(post_save, sender=Appointment)
def appointment_created(sender, instance, created, **kwargs):
    if created:
        shop_email = instance.shop.email
        send_appointment_email(shop_email, instance)
