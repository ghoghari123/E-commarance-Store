from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required(login_url="login_page")
def home(request):
    return render(request,"home.html")

def register(request):
    if request.method == 'POST':
        data = request.POST
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        username = data.get("username")
        password = data.get("password")

        user = User(
            first_name = first_name,
            last_name = last_name,
            username = username,
        )
        user.set_password(password)
        user.save() 
        return  redirect("login_page")     

    return render(request,"register.html")

def login_page(request):
    
    if request.method == 'POST':
        data = request.POST
        username = data.get("username")
        password = data.get("password")

        user = authenticate(
            username = username,
            password = password
        )
        if user is None:
            return redirect("home",{"err":"Invalid Credentials...!"})
        else:
            login(request,user)
            return redirect("home")
        
    if request.user.is_authenticated:
        return redirect("home")

    return render(request,"login_page.html")

def logout_page(request):
    logout(request)
    return render(request,"login_page.html")
