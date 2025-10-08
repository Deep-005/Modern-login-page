from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import *

def signUp(request):
    if request.method == 'POST':
        username = request.POST.get('user') 
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('signUp')

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('home') 
        
    return render(request, "signUp.html")

def signIn(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # Redirect to index page after login
        else:
            messages.error(request, "Invalid username or password")
            return redirect('signIn')
    return render(request, "signIn.html")


@login_required(login_url='signIn')
def home(request):
    return render(request, "home.html")


def contact(request):
    if request.method=="POST":
        nm = request.POST.get('name')
        em = request.POST.get('email')
        pnum = request.POST.get('phone')
        msg = request.POST.get('message')
        print(">>>>>>>", nm, em, pnum, msg)
        user = Contact(name=nm, email=em, phone=pnum, message=msg)
        user.save()
    return render(request, 'contact.html')
