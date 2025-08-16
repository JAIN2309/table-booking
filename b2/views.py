
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,login,logout

def ADMIN_INDEX(request):
    return render(request,'Template/ADMIN_INDEX.html')


def USER_LOGIN(request):
    if request.method == 'POST':
        username = request.POST.get('name')
        password = request.POST.get('password')

        if username=='krish' and password=='23':
            return redirect('ADMIN_INDEX')
        
        try:
            user = User.objects.get(username=username)
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                
                # If the user is a BARBER, check the role explicitly
                try:
                    role = user.profile.role  # Adjust according to your user model
                except AttributeError:
                    role = 'USER'  # Default role if profile or role field does not exist

                if role == 'BARBER':
                    return redirect('BARBER_DASHBOARD')
                else:  # For USER and other roles
                    return redirect('USER_INDEX')
                
            else:
                messages.error(request, 'Password is incorrect')
        except User.DoesNotExist:
            messages.error(request, 'Username does not exist')

        return redirect('USER_LOGIN')

    return render(request, 'Template/USER_LOGIN.html')

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.core.validators import RegexValidator

def validate_password(password):
    errors = []

    # Define validators
    min_length_validator = MinLengthValidator(limit_value=8)
    max_length_validator = MaxLengthValidator(limit_value=25)
    uppercase_validator = RegexValidator(r'[A-Z]', 'Password must contain at least one uppercase letter.')
    lowercase_validator = RegexValidator(r'[a-z]', 'Password must contain at least one lowercase letter.')
    number_validator = RegexValidator(r'[0-9]', 'Password must contain at least one number.')
    special_char_validator = RegexValidator(r'[!@#$%^&*(),.?":{}|<>]', 'Password must contain at least one special character.')

    try:
        min_length_validator(password)
    except ValidationError as e:
        errors.append(e.message)

    try:
        max_length_validator(password)
    except ValidationError as e:
        errors.append(e.message)

    try:
        uppercase_validator(password)
    except ValidationError as e:
        errors.append(e.message)

    try:
        lowercase_validator(password)
    except ValidationError as e:
        errors.append(e.message)

    try:
        number_validator(password)
    except ValidationError as e:
        errors.append(e.message)

    try:
        special_char_validator(password)
    except ValidationError as e:
        errors.append(e.message)

    return errors

def USER_REGISTER(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        password = request.POST['password']
        rpassword = request.POST['rpassword']
        role = request.POST['role']


        errors = []

        # Check if passwords match
        if password != rpassword:
            errors.append('Passwords do not match.')

        # Validate username and email
        if User.objects.filter(username=name).exists():
            errors.append('User already exists.')
        if User.objects.filter(email=email).exists():
            errors.append('Email already exists.')

        # Validate password requirements
        password_errors = validate_password(password)
        errors.extend(password_errors)

        # Display errors and re-render form if there are any issues
        if errors:
            for error in errors:
                messages.warning(request, error)
            return render(request, 'USER_REGISTER.html')

        # Create the user if all validations pass
        user = User.objects.create_user(username=name, email=email, password=password)
        user.save()

        profile = Profile.objects.create(user=user, role=role)  # Save the role
        profile.save()


        messages.success(request, 'User registered successfully.')
        return redirect('USER_LOGIN')

    return render(request, 'USER_REGISTER.html')

def logoutpage(request):
    logout(request)
    return redirect('USER_LOGIN')

def custom_404(request, exception=None):
    return render(request, '404.html', status=404)

@login_required(login_url='/USER_LOGIN/')
def USER_INDEX(request):
    if not request.user.is_authenticated:
        print("User is not authenticated")
    return render(request, 'Template/USER_INDEX.html')
def HOME(request):
    return render(request,'Template/HOME.html')
def CONTACT(request):
    return render(request, 'Template/CONTACT_US.html')
def ABOUT(request):
    return render(request,'Template/ABOUT_US.html')
def USER_PROFILE(request):
    current_username = request.user.username # Get the current logged-in user
    
    # Query to get the last entry for the current user
    last_entry = User.objects.filter(username=current_username).first()
    return render(request,'Template/USER_PROFILE.html',{'last_entry':last_entry})
def VIEW_USER(request):
    # Filter users where the related profile's role is 'USER'
    users = User.objects.exclude(profile__role='BARBER').values('username', 'last_login', 'email', 'date_joined')

    return render(request, 'Template/VIEW_USER.html', {'users': users})
def VIEW_BARBER(request):
    # Filter users where the related profile's role is 'USER'
    users = User.objects.filter(profile__role='BARBER').values('username', 'last_login', 'email', 'date_joined')

    return render(request, 'Template/VIEW_BARBER.html', {'users': users})

def BARBER_DASHBOARD(request):
    return render(request,'Template/BARBER_DASHBOARD.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django import forms
from .models import BarberShop, Profile

# Define the form class within views.py
class BarberShopForm(forms.ModelForm):
    DAYS_CHOICES = [
        ('mon', 'Monday'),
        ('tue', 'Tuesday'),
        ('wed', 'Wednesday'),
        ('thu', 'Thursday'),
        ('fri', 'Friday'),
        ('sat', 'Saturday'),
        ('sun', 'Sunday'),
    ]

    days_open = forms.MultipleChoiceField(
        choices=DAYS_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        label='Days Open'
    )

    class Meta:
        model = BarberShop
        fields = [
            'shop_name',
            'shop_address',
            'opening_time',
            'closing_time',
            'days_open',
            'shop_image',
            'shop_interior_image',
            'shop_owner_image',
            'visiting_card_image',
            'contact_number',
            'owner_email',
        ]
        widgets = {
            'opening_time': forms.TimeInput(attrs={'type': 'time'}),
            'closing_time': forms.TimeInput(attrs={'type': 'time'}),
        }

def ADD_SHOP(request):
    if request.method == 'POST':
        form = BarberShopForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Barber shop added successfully.')
            return redirect('BARBER_DASHBOARD')  # Replace with your success page or URL name
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BarberShopForm()

    return render(request, 'ADD_SHOP.html', {'form': form})

def ADD_SHOP_DETAILS(request):
    # Retrieve all BarberShop records from the database
    shops = BarberShop.objects.all()
    
    # Pass the retrieved data to the template context
    return render(request, 'ADD_SHOP_DETAILS.html', {'shops': shops})

from django.shortcuts import render, redirect, get_object_or_404

def edit_shop(request, shop_id):
    shop = get_object_or_404(BarberShop, id=shop_id)

    if request.method == 'POST':
        form = BarberShopForm(request.POST, request.FILES, instance=shop)
        if form.is_valid():
            form.save()
            messages.success(request, 'Shop updated successfully.')
            return redirect('ADD_SHOP_DETAILS')
    else:
        form = BarberShopForm(instance=shop)

    return render(request, 'EDIT_SHOP_DETAILS.html', {'form': form, 'shop': shop})

def delete_shop(request, shop_id):
    shop = get_object_or_404(BarberShop, id=shop_id)
    if request.method == 'POST':
        shop.delete()
        messages.success(request, 'Shop deleted successfully.')
        return redirect('ADD_SHOP_DETAILS')
    return render(request, 'ADD_SHOP_DETAILS.html', {'shop': shop})

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import BarberShop, Appointment
from math import radians, sin, cos, sqrt, atan2

def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Radius of Earth in kilometers
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c

@csrf_exempt
def update_location(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            latitude = float(data.get('latitude'))
            longitude = float(data.get('longitude'))
            
            # Save location to session
            request.session['latitude'] = latitude
            request.session['longitude'] = longitude
            
            return JsonResponse({'status': 'success'})
        except (ValueError, TypeError):
            return JsonResponse({'status': 'fail'}, status=400)
    
    return JsonResponse({'status': 'fail'}, status=400)

def nearby_shops_view(request):
    shops = BarberShop.objects.all()
    return render(request,'APPOINTEMENT.html',{'shops':shops})

def all_appointments(request):
    appointments = Appointment.objects.select_related('shop').order_by('appointment_date', 'appointment_time')
    return render(request, 'all_appointments.html', {'appointments': appointments})
def user_appointments(request):
    user = request.user
    appointments = Appointment.objects.filter(user=user)
    return render(request, 'user_appointments.html', {'appointments': appointments})

from django.shortcuts import render, get_object_or_404, redirect
from django.core.mail import send_mail
from django import forms
from .models import BarberShop, Appointment, OTP
from django.contrib.auth.decorators import login_required

class AppointmentForm(forms.Form):
    customer_name = forms.CharField(max_length=100)
    customer_phone = forms.CharField(max_length=15)
    appointment_date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    appointment_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))

@login_required
def appointment_form(request, shop_id):
    shop = get_object_or_404(BarberShop, id=shop_id)

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            customer_name = form.cleaned_data['customer_name']
            customer_phone = form.cleaned_data['customer_phone']
            appointment_date = form.cleaned_data['appointment_date']
            appointment_time = form.cleaned_data['appointment_time']

            # Create and save the appointment
            appointment = Appointment.objects.create(
                shop=shop,
                customer_name=customer_name,
                customer_phone=customer_phone,
                appointment_date=appointment_date,
                appointment_time=appointment_time,
                user=request.user,  # Assign the logged-in user
            )

            # Generate and save OTP
            otp = OTP(
                email=shop.owner_email,
                phone_number=customer_phone,
                appointment=appointment
            )
            otp.generate_otp()  # Ensure this method is correctly implemented

            # Send OTP via email to customer and shop owner
            message = f"Your OTP for booking at {shop.shop_name} is {otp.otp_code}"
            # send_mail(
            #     'Your OTP Code',
            #     message,
            #     'krishjain641@gmail.com',  # From email
            #     [shop.owner_email],  # To shop owner email
            #     fail_silently=False,
            # )
            
            # Assuming you also want to send OTP to the customer via SMS or another method:
            # Note: send_mail is used here, but you might want to use an SMS API for customer phone

            return render(request, 'USER_INDEX.html', {'otp_id': otp.id})
    else:
        form = AppointmentForm()
    
    return render(request, 'appointment_form.html', {'shop': shop, 'form': form})

from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags

def send_appointment_email(shop_email, appointment_details):
    subject = 'New Appointment Scheduled'
    html_message = render_to_string('appointment_email.html', {'appointment': appointment_details})
    plain_message = strip_tags(html_message)
    from_email = 'krishjain641@gmail.com'
    
    send_mail(subject, plain_message, from_email, [shop_email], html_message=html_message)

from django.shortcuts import render, get_object_or_404
from .models import BarberShop, Appointment

def barber_appointments(request, shop_id):
    # Retrieve the specific shop
    shop = get_object_or_404(BarberShop, id=shop_id)
    
    # Retrieve all appointments for this shop
    appointments = Appointment.objects.filter(shop=shop).order_by('appointment_date', 'appointment_time')

    # Pass shop details and appointments to the template
    return render(request, 'barber_appointments.html', {'shop': shop, 'appointments': appointments})