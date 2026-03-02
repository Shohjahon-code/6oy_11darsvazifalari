from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required 
from app.decarators import login_not_required
from .forms import RegisterForm


# Create your views here.

@login_not_required()
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RegisterForm()

    

    return render(request, 'user/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('login')
    else:
        form = AuthenticationForm()

    return render(request, 'user/login.html', {'form': form})


@login_required(login_url=reverse_lazy('home'))
def logout_view(request):
    if request.user.is_authenticated:
        logout(request)         
    return redirect('login')
