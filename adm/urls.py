
from django.urls import path
from .views import *

urlpatterns = [
   path('signup',signup,name = 'signup'),
   path('',signin,name='signin'),
   path('signin',signin,name='signin'),
   path('upload',upload,name='upload_image'),
   path('home',welcome,name='welcome'),   
   path('men_shirt',men_shirt),
   path('women_shirt',women_shirt),
   path('tshirt',men_tshirt),
   path('wtshirt',women_tshirt),
   path('pants',pant_display),
   path('wpants',women_pant),
   path('kurti',kurti_display),
   path('glass',glass),
   path('watches',watches),
   path('perfume',perfume),
   path('hoodie',hoodie),
   path('shoe',shoe),
   path('product_details/<pk>',product_details,name='product_details'),
   # path('welcome',welcome,name='welcome'),
   path('order/<c>',order,name='order'),
   path('add_to_cart/<product_id>',add_to_cart,name='add_to_cart'),
   path('cart',cart_page,name='cart_page'),
   path('view',view,name='view'),   

   path('buy/<b>',buy_product,name='buy'),
   path('buy_all',buy_all,name='buy_all'),
   path('address/<id>',address,name='address'),
   path('address_cart',address_cart,name='address_cart'),
   
   path('payment/<c>',payment,name='payment'),
   path('review/<product_id>',review,name='review'),
   path('my_order',my_order,name='my_order'),
   path('admin',admin,name='admin'),
   path('adminsignin',adminsignin,name='adminsignin'),
   path('adminsignup',adminsignup,name='adminsignup'),
   path('admin_logout',admin_logout,name='admin_logout'),
   path('deleteproduct/<id>',deleteproduct,name='deleteproduct'),
   path('updateproduct/<pk>',updateproduct,name='updateproduct'),
   path('searchproduct',searchproduct,name='searchproduct')

]

