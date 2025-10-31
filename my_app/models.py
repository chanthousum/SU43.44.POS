from django.db import models
class Category(models.Model):
    category_name=models.CharField(max_length=50,null=False,blank=False,unique=True)

class Product(models.Model):
    product_name = models.CharField(max_length=50, null=False, blank=False, unique=True)
    barcode = models.BigIntegerField(null=False, blank=False, unique=True)
    sell_price = models.FloatField(null=False, blank=False)
    unit_in_stock = models.IntegerField(null=False, blank=False)
    photo = models.ImageField(upload_to="media/", null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
