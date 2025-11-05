from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Car
from django.db.models import Q

def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('car_list')
        return render(request, "login.html", {"error": "Invalid credentials"})
    return render(request, "login.html")

def logout_user(request):
    logout(request)
    return redirect('login')

@login_required
def car_list(request):
    search = request.GET.get('search', '')
    cars = Car.objects.filter(
        Q(brand__icontains=search) | Q(model__icontains=search)
    )
    return render(request, 'carapp/car_list.html', {'cars': cars, 'search': search})

@login_required
def car_add(request):
    if request.method == "POST":
        brand = request.POST['brand']
        model = request.POST['model']
        year = request.POST['year']
        price = request.POST['price']
        description = request.POST['description']
        image = request.FILES.get('image')

        Car.objects.create(
            brand=brand,
            model=model,
            year=year,
            price=price,
            description=description,
            image=image
        )
        return redirect('car_list')

    return render(request, 'carapp/car_add.html')



