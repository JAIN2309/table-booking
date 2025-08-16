from geopy.geocoders import Nominatim

def get_coordinates(address):
    """
    Fetch latitude and longitude for a given address using OpenStreetMap Nominatim API.
    
    :param address: The address to geocode
    :return: A tuple containing latitude and longitude
    """
    geolocator = Nominatim(user_agent="my_app")
    location = geolocator.geocode(address)
    if location:
        return location.latitude, location.longitude
    else:
        raise ValueError("Address not found.")
from twilio.rest import Client
from django.conf import settings

def send_sms(phone_number, message):
    # Initialize Twilio client
    client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

    try:
        # Send SMS
        message = client.messages.create(
            body=message,
            from_=settings.TWILIO_PHONE_NUMBER,
            to=phone_number
        )
        print(f"Message sent to {phone_number}: {message.sid}")
    except Exception as e:
        print(f"Failed to send SMS: {e}")