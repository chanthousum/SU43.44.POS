from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home(request):
    data={"name":"CoCa"}
    return render(request,"index.html",context=data)
def find_by_id(request,id):
    return HttpResponse(f"Id{id}")
def content(request):
    return render(request,"pages/content.html")