from django.db import models
from django.contrib.auth.models import User
import datetime
import os


def getFilename(request,filename):
    now_time=datetime.datetime.now().strftime('%Y%m%d%H:%M:%S')
    new_file="%s%s"%(now_time,filename)
    return os.path.join('uploads',new_file)

class categeroy(models.Model):
    name=models.CharField(max_length=150,null=False,blank=False)
    image=models.ImageField(upload_to=getFilename,null=True,blank=True)
    descrption=models.TextField(max_length=500,null=False,blank=False)
    status=models.BooleanField(default=False,help_text='0-show,1-hidden')
    create_at=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
       
    
     
    
class product (models.Model):
    catageroy=models.ForeignKey(categeroy,on_delete=models.CASCADE)
    name=models.CharField(max_length=150,null=False,blank=False)
    vendor=models.CharField(max_length=150,null=False,blank=False)
    product_image=models.ImageField(upload_to=getFilename,null=True,blank=True)
    quantity=models.IntegerField(null=False,blank=False)
    original_price=models.FloatField(max_length=100,null=False,blank=False)
    selling_price=models.FloatField(max_length=100,null=False,blank=False)
    descrption=models.TextField(max_length=500,null=False,blank=False)
    status=models.BooleanField(default=False,help_text='0-show,1-hidden')
    trending=models.BooleanField(default=False,help_text='0-default,1-trending')
    create_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    


class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    Product=models.ForeignKey(product,on_delete=models.CASCADE)
    products_qty=models.IntegerField(null=False,blank=False)
    create_at=models.DateTimeField(auto_now_add=True)

    @property
    def Total_cost(self):
        return self.products_qty*self.Product.selling_price
    
class favourits (models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    Product=models.ForeignKey(product,on_delete=models.CASCADE)
    create_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user
 