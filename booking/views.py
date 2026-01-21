from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Ticket


def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'booking/register.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('book_ticket')
        else:
            return render(request, 'booking/login.html', {'error': 'Invalid credentials'})

    return render(request, 'booking/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')



# Distance mapping
DISTANCE_MAP = {
    ('Gudalur', 'Bangalore'): 335,
    ('Ooty', 'Bangalore'): 400,
    ('Gudalur', 'Coimbatore'): 180,
    ('Ooty', 'Coimbatore'): 110,
}

@login_required
def book_ticket(request):
    if request.method == "POST":
        source = request.POST['source']
        destination = request.POST['destination']
        date = request.POST['date']

        distance = DISTANCE_MAP.get((source, destination), 0)
        price = distance  # ₹1 per km

        Ticket.objects.create(
            user=request.user,
            source=source,
            destination=destination,
            date=date,
            price=price
        )
        return redirect('my_tickets')

    return render(request, 'booking/book_ticket.html')



@login_required
def my_tickets(request):
    tickets = Ticket.objects.filter(user=request.user)
    return render(request, 'booking/my_tickets.html', {'tickets': tickets})
