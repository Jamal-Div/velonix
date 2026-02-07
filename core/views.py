from django.shortcuts import redirect, render
from .models import Bike
from django.urls import reverse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
def home(request):
    return render(request, 'main.html')


def demo(request):
    return render(request, 'Demo.html')

def sebet(request):
    return render(request, 'Səbət.html')

def index(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        brend = request.POST.get('brend')
        track = request.FILES.get('track')
        print(f"Name: {name}, Price: {price}, Brend: {brend}, Track: {track}")
        bike = Bike(name=name, price=price, brend=brend, track=track)      
        bike.save()
        return redirect('dagbike')
    return render(request, 'index.html')

def dag_bike(request):
    bikes = Bike.objects.order_by('-id')
    return render(request, 'Dağ_bike.html', {"bikes": bikes})


def bike_list(request):
    bikes = Bike.objects.all()
    return render(request, 'bike_list.html', {"bikes": bikes})

def bike_detail(request, bike_id):
    bike = Bike.objects.get(id=bike_id)
    return render(request, 'bike_detail.html', {"bike": bike})

def bike_edit(request, bike_id):
    bike = Bike.objects.get(id=bike_id)
    if request.method == 'POST':
        bike.name = request.POST.get('name')
        bike.price = request.POST.get('price')
        bike.brend = request.POST.get('brend')
        if request.FILES.get('track'):
            bike.track = request.FILES.get('track')
        bike.save()
    return render(request, 'bike_edit.html', {"bike": bike})

def bike_delete(request, bike_id):
    bike = Bike.objects.get(id=bike_id)
    if request.method == 'POST':
        bike.delete()
        return redirect('bike_list')
    return render(request, 'bike_delete.html', {"bike": bike})

def login_wiew(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = User.objects.filter(username=username, password=password).first()
        if user is not None:
            return redirect('home')
        else:
            return render(request, 'bike_login.html', {"error": "Invalid username or password."})
    return render(request, 'bike_login.html')

def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')   
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            return render(request, 'bike_register.html', {"error": "Passwords do not match."})
        if User.objects.filter(username=username).exists():
            return render(request, 'bike_register.html', {"error": "Username already exists."})
        
        user = User.objects.create_user(first_name=first_name, last_name=last_name, username=username, password=password)
        user.save()
        return redirect('login')
    return render(request, 'bike_register.html')

def əlaqə(request):
    return render(request, 'əlaq.html')

def kredit(request):
    return render(request, 'kredit.html')