from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from .models import Reservation
from .models import MenuCategory
from datetime import datetime, date
import re
from django.contrib import messages
from .models import GalleryCategory, GalleryItem
from .models import Review
from .models import ContactMessage


def home(request):
    latest_reviews = Review.objects.all().order_by('-created_at')[:3]
    return render(request, 'home.html', {'latest_reviews': latest_reviews})


def about(request):
    return render(request, 'about.html')


  # add this import

def menu(request):
    categories = MenuCategory.objects.prefetch_related('items').all()
    return render(request, 'menu.html', {'categories': categories})

def gallery(request):
    return render(request, 'gallery.html')


def contact(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message_text = request.POST.get('message')

        if full_name and email and message_text:
            ContactMessage.objects.create(
                full_name=full_name,
                email=email,
                subject=subject,
                message=message_text
            )
            messages.success(request, "Your message has been sent successfully!")
            return redirect('contact')

    return render(request, 'contact.html')




@login_required(login_url='login')
def reservation(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        res_date = request.POST.get('date')
        res_time = request.POST.get('time')
        message = request.POST.get('message', '')

        form_data = {
            'name': name, 'email': email, 'phone': phone,
            'date': res_date, 'time': res_time, 'message': message,
        }

        if not re.match(r'^[6-9]\d{9}$', phone):
            messages.error(request, "Please enter a valid 10-digit mobile number starting with 6-9.")
            return render(request, 'reservation.html', {'form_data': form_data})

        try:
            selected_date = datetime.strptime(res_date, '%Y-%m-%d').date()
            selected_time = datetime.strptime(res_time, '%H:%M').time()
            selected_datetime = datetime.combine(selected_date, selected_time)

            if selected_datetime < datetime.now():
                messages.error(request, "You cannot book a table in the past. Please choose a future date and time.")
                return render(request, 'reservation.html', {'form_data': form_data})

        except (ValueError, TypeError):
            messages.error(request, "Invalid date or time format.")
            return render(request, 'reservation.html', {'form_data': form_data})

        request.session['reservation_data'] = form_data
        return redirect('select_table')

    return render(request, 'reservation.html')

@login_required(login_url='login')
def select_table(request):
    data = request.session.get('reservation_data')

    if not data:
        return redirect('reservation')

    if request.method == "POST":
        table_type = request.POST.get('table_type')

        Reservation.objects.create(
            user=request.user,
            table_type=table_type,
            **data
        )

        del request.session['reservation_data']
        return render(request, 'reservation_success.html', {
            'table_type': dict(Reservation.TABLE_CHOICES).get(table_type),
            'data': data,
        })

    return render(request, 'select_table.html', {'data': data})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            next_url = request.POST.get('next')
            return redirect(f"/login/?next={next_url}" if next_url else 'login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form, 'next': request.GET.get('next', '')})


def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect(request.POST.get('next') or 'home')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form, 'next': request.GET.get('next', '')})


def user_logout(request):
    logout(request)
    return redirect('home')


def gallery(request):
    categories = GalleryCategory.objects.all()
    items = (
        GalleryItem.objects
        .filter(is_active=True)
        .select_related('category')
    )
 
    context = {
        'categories': categories,
        'items': items,
    }
    return render(request, 'gallery.html', context)

def reviews(request):
    all_reviews = Review.objects.all().order_by('-created_at')

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect(f"/login/?next=/reviews/")

        rating = request.POST.get('rating')
        comment = request.POST.get('comment')

        if rating and comment:
            Review.objects.create(user=request.user, rating=rating, comment=comment)
            return redirect('reviews')

    return render(request, 'reviews.html', {'reviews': all_reviews})
 