from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render, redirect
from my_app.models import Category
# Create your views here.
def index(request):
    categories=Category.objects.all()
    data={"categories":categories}
    return render(request, "pages/categoies/index.html", context=data)
def show(request):
    return render(request,"pages/categoies/create.html")
def create(request):
    category=Category()
    category.category_name=request.POST['category_name']
    category.full_clean()
    category.save()
    if(category.pk):
        messages.success(request, "Category created successfully")
    return redirect("/category/show")

