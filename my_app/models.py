from django.db import models
class Category(models.Model):
    category_name=models.CharField(max_length=50,null=False,blank=False,unique=True)


