"""
URL configuration for barber project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from b2 import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('USER_LOGIN/',views.USER_LOGIN,name='USER_LOGIN'),
    path('USER_REGISTER/',views.USER_REGISTER,name='USER_REGISTER'),
    path('USER_INDEX/',views.USER_INDEX,name='USER_INDEX'),
    path('logout/',views.logoutpage,name='logout'),
    path('CONTACT_US/',views.CONTACT, name='CONTACT_US'),
    path('ABOUT_US/',views.ABOUT,name='ABOUT_US'),
    path('USER_PROFILE/',views.USER_PROFILE),
    path('VIEW_USER/',views.VIEW_USER),
    path('VIEW_BARBER/',views.VIEW_BARBER),
    path('ADMIN_INDEX/',views.ADMIN_INDEX,name='ADMIN_INDEX'),
    path('',views.HOME),
    path('BARBER_DASHBOARD/',views.BARBER_DASHBOARD,name='BARBER_DASHBOARD'),
    path('ADD_SHOP/',views.ADD_SHOP, name='ADD_SHOP'),
    path('ADD_SHOP_DETAILS/',views.ADD_SHOP_DETAILS, name='ADD_SHOP_DETAILS'),
    path('edit/<int:shop_id>/',views.edit_shop, name='EDIT_SHOP_DETAILS'),
    path('delete/<int:shop_id>/',views.delete_shop, name='ADD_SHOP_DETAILS'),
    path('nearby_shops/',views.nearby_shops_view, name='nearby_shops'),
    path('book-appointment/<int:shop_id>/', views.appointment_form, name='book_appointment'), 
    path('user_appointments/', views.user_appointments, name='user_appointments'),
 
    path('all_appointments/', views.all_appointments, name='all_appointments'),
   
    # URL pattern for viewing appointments for a specific shop
    path('shop/<int:shop_id>/appointments/', views.barber_appointments, name='barber_appointments'),
    # Other URL patterns...

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
