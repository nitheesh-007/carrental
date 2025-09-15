from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Car, Booking
from .forms import BookingForm
from django.contrib.auth import logout
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.decorators.http import require_GET
from django.core.mail import send_mail
from django.conf import settings















def home(request):
    cars = Car.objects.filter(available=True)[:4]
    return render(request, 'home.html', {'cars': cars})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def cars_list(request):
    cars = Car.objects.filter(available=True)
    return render(request, 'cars.html', {'cars': cars})




@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booked_on')
    return render(request, 'my_booking.html', {'bookings': bookings})



@login_required
def my_account(request):
    return render(request, 'my_account.html')

@login_required
def dashboard(request):
    if not request.user.is_staff:
        return redirect('home')
    bookings = Booking.objects.order_by('-booked_on')
    return render(request, 'dashboard.html', {'bookings':bookings})

@require_GET
def logout_get(request):
    logout(request)
    return redirect('home')  
class SignupView(CreateView):
    form_class = UserCreationForm
    template_name = 'signup.html'
    success_url = reverse_lazy('login')


 

def book_car(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.car = car
            booking.user = request.user
            booking.save()
            return redirect('booking_success')
    else:
        form = BookingForm()

    return render(request, 'book_car.html', {'form': form, 'car': car})




def booking_success(request):
    return render(request, 'booking_success.html')



def contact_view(request):
    message_sent = False

    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        message = request.POST.get('message', '')

        if name and email and message:
            full_message = f"New contact message:\n\nName: {name}\nEmail: {email}\n\nMessage:\n{message}"

            send_mail(
                subject=f"Contact Form Submission from {name}",
                message=full_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=['your_email@gmail.com'],  # Replace with where you want to receive the message
                fail_silently=False,
            )

            message_sent = True

    return render(request, 'contact.html', {'message_sent':message_sent})

# Create your views here.
