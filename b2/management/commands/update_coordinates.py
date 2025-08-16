# update_coordinates.py
from django.core.management.base import BaseCommand
from b2.models import BarberShop
from b2.utils import get_coordinates

class Command(BaseCommand):
    help = 'Update coordinates for barber shops'

    def handle(self, *args, **options):
        shops = BarberShop.objects.filter(latitude__isnull=True, longitude__isnull=True)
        for shop in shops:
            try:
                latitude, longitude = get_coordinates(shop.shop_address)
                shop.latitude = latitude
                shop.longitude = longitude
                shop.save()
                self.stdout.write(self.style.SUCCESS(f'Updated {shop.shop_name}'))
            except ValueError as e:
                self.stdout.write(self.style.ERROR(f'Error for {shop.shop_name}: {e}'))
