from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Category, Car
from .forms import CategoryForm, CarForm
from .decarators import permission_required


def index(request):
    categories = Category.objects.all()
    cars = Car.objects.all()
    return render(request, 'app/index.html', {
        "categories": categories,
        "cars": cars,
    })



@login_required
@permission_required(model=Category, perm='app.add_category')
def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm()

    return render(request, 'app/category_form.html', {"form": form})


@login_required
@permission_required(model=Category, perm='app.change_category')
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CategoryForm(instance=category)

    return render(request, 'app/category_form.html', {"form": form})


@login_required
@permission_required(model=Category, perm='app.delete_category')
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        category.delete()

    return redirect('home')





@login_required
@permission_required(model=Car, perm='app.add_car')
def car_create(request):
    if request.method == "POST":
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            car = form.save(commit=False)
            car.owner = request.user  
            car.save()
            return redirect('home')
    else:
        form = CarForm()

    return render(request, 'app/car_form.html', {"form": form})


@login_required
@permission_required(model=Car, perm='app.change_car')
def car_update(request, pk):
    car = get_object_or_404(Car, pk=pk)

    if request.method == "POST":
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CarForm(instance=car)

    return render(request, 'app/car_form.html', {"form": form})


@login_required
@permission_required(model=Car, perm='app.delete_car')
def car_delete(request, pk):
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':
        car.delete()

    return redirect('home')


def get_car(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'app/car_detail.html', {'car': car})