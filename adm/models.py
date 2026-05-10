from django.db import models
from django.contrib.auth.models import User

class Imagemodel(models.Model):
    name = models.CharField(max_length=50)
    brand = models.CharField(max_length=50,null=True)
    category = models.CharField(max_length=50)
    price = models.IntegerField()
    size = models.CharField(max_length=10,null=True)
    image = models.ImageField(upload_to='product/',null=True)
    image1 =models.ImageField(upload_to='product/',null=True)
    image2 =models.ImageField(upload_to='product/',null=True)
    image3 =models.ImageField(upload_to='product/',null=True)
    stock = models.IntegerField(null=True)
        
class Order(models.Model):
    customer = models.ForeignKey(User,on_delete=models.CASCADE)
    order_date = models.DateField(auto_now_add=True) 
    total_amount =  models.IntegerField(null=True)
    status = models.CharField(max_length=20,default='pending')

class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    product = models.ForeignKey(Imagemodel,on_delete=models.CASCADE)
    quantity = models.IntegerField(default =1)

class Address(models.Model):
    name = models.CharField(max_length=20)
    mobile = models.CharField()
    pincode =  models.CharField()
    house_number =  models.CharField()
    address = models.CharField(max_length=100)
    town =  models.CharField(max_length=50)
    city =  models.CharField(max_length=50)

class Payment(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    payment_type = models.CharField(max_length=20)
    card_number = models.CharField(max_length=16,null=True)
    valid_date = models.CharField(max_length=10,null=True)
    card_username = models.CharField(max_length=20,null=True)
    amount = models.IntegerField()
    payment_status =models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

class Cart(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class CartItem(models.Model):
    cart = models.ForeignKey(Cart,on_delete=models.CASCADE)
    product = models.ForeignKey(Imagemodel,on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

class Review(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    review = models.CharField(max_length=200)
    product = models.ForeignKey(Imagemodel,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    