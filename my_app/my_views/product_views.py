from unicodedata import category

from django.core.paginator import Paginator

from django.contrib import messages
from django.http import HttpResponse
from django.shortcuts import render, redirect
from my_app.models import Category, Product


# Create your views here.
def index(request):
    if request.method == "POST":
        products=Product()
        products.category_name=request.POST['search_item']
        products = Product.objects.filter(category_name__icontains=products.product_name)
        paginator = Paginator(products, 10)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        data = {"products": page_obj, "count_item": products.count()}
    else:
        products=Product.objects.all()
        paginator = Paginator(products, 10)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        data={"products":page_obj,"count_item":products.count()}
    return render(request, "pages/products/index.html", context=data)
def show(request):
    categories=Category.objects.all()
    data={"categories":categories}
    return render(request,"pages/products/create.html",context=data)
def create(request):
    product=Product()
    product.product_name=request.POST['product_name']
    product.barcode = request.POST['barcode']
    product.sell_price = request.POST['sell_price']
    product.unit_in_stock = request.POST['unit_in_stock']
    product.category_id = request.POST['category_id']
    if len(request.FILES)>0:
        product.photo = request.FILES['photo']
    else:
        product.photo=""
    product.full_clean()
    product.save()
    if(product.pk):
        messages.success(request, "Product created successfully")
    return redirect("/product/show")
def delete_by_id(request,id):
    product=Product.objects.get(pk=id)
    if product.photo != "":
        product.photo.delete()
    product.delete()
    messages.success(request, "Product deleted successfully")
    return redirect("/product/index")
def edit_by_id(request,id):
    product=Product.objects.get(pk=id)
    categories = Category.objects.all()
    data={"product":product,"categories":categories}
    return render(request,"pages/products/edit.html",context=data)
def update_by_id(request,id):
    product_existing=Product.objects.get(pk=id)
    product_existing.product_name = request.POST['product_name']
    product_existing.barcode = request.POST['barcode']
    product_existing.sell_price = request.POST['sell_price']
    product_existing.unit_in_stock = request.POST['unit_in_stock']
    product_existing.category_id = request.POST['category_id']
    if product_existing.photo != "":
        if len(request.FILES)>0:
            product_existing.photo.delete()
            product_existing.photo = request.FILES['photo']
    else:
        if len(request.FILES)>0:
            product_existing.photo = request.FILES['photo']
        else:
            product_existing.photo=""
    product_existing.full_clean()
    product_existing.save()
    messages.success(request, "Product updated successfully")
    return redirect(f"/product/edit_by_id/{id}")

