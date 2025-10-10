
from django.contrib import admin
from django.urls import path
from my_app import views
from my_app.my_views import category_views

urlpatterns = [
    path("",views.home,name="/"),
    path("find_by_id/<id>",views.find_by_id),
    path("content",views.content),
    path("category/index",category_views.index),
    path("category/show",category_views.show),
    path("category/create",category_views.create),
    path("category/delete_by_id/<id>", category_views.delete_by_id),
    path("category/edit_by_id/<id>", category_views.edit_by_id),
    path("category/update_by_id/<id>", category_views.update_by_id)
    ]


