from unicodedata import category

from django.contrib.auth import authenticate, login, logout
from django.core.paginator import Paginator

from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render, redirect
from my_app.models import Category
# Create your views here.
def my_login(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user=authenticate(username=username, password=password)
        if user:
            if user.is_active:
                login(request, user)
                return redirect("/")
        else:
            messages.error(request, "Invalid username or password.")
    return render(request,"pages/auths/login.html")
def my_logout(request):
    logout(request)
    return redirect("/")

