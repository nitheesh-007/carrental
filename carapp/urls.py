from django.urls import path
from . import views
from django.contrib.auth.views import LoginView
from .views import SignupView,logout_get


urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact_view, name='contact'),
    path('cars/', views.cars_list, name='cars'),
    path('book/<int:car_id>/', views.book_car, name='book_car'),
    path('book/', views.book_car, name='book'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('my-account/', views.my_account, name='my_account'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login',LoginView.as_view(template_name='Login.html'),name='login'),
    path('signup/', SignupView.as_view(), name='signup'), 
    path('logout/', logout_get,name='logout'),
    path('booking-success/', views.booking_success, name='booking_success'),
   
]