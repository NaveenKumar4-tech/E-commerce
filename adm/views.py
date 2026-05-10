from django.shortcuts import render,redirect ,get_object_or_404
from .models import *
from django.contrib.auth import authenticate,login,logout
from django.db.models import Sum,Count,Q

def signup(request):
    if request.method == 'POST':
        User.objects.create_user(
                username=request.POST['username'],
                email=request.POST.get('email'),
                password=request.POST['password1']  # Django will hash this automatically
        )            
        return redirect('/signin')
            
    return render(request, 'signup.html')

def signin(request):
    # return render (request,'signin.html')
    if request.method == 'POST':
        name = request.POST.get('username')
        password = request.POST.get('password1')
        
        # print(f"Login attempt for: {name}")
            
        # Authenticate
        user = authenticate(request, username=name, password=password )
        # user = abc
        # user = None
        print(f"Authenticate returned: {user}")
        
        if user is not None:
            login(request, user)
            # print(request.user.username)
            return redirect('/home')
        else:
            return render(request, 'signin.html',{"error" : "Invalid credientials"})
    
    return render(request, 'signin.html')

# def customers(request):
   

def home(request):
    return render (request , 'homepage.html')

def welcome(request):
    products = Imagemodel.objects.all()
    return render(request,'home.html',{'products':products} )

# ----------viewing images --------
def upload(request):

    if request.method == "POST":
        name = request.POST.get("name")
        brand = request.POST.get("brand")
        price = request.POST.get("price")
        image = request.FILES.get("image")
        category = request.POST.get("category")
        size = request.POST["size"]
        image1 = request.FILES["image1"]
        image2 = request.FILES["image2"]
        image3 = request.FILES["image3"]
        stock = request.POST["stock"]

        Imagemodel.objects.create(
            name=name,
            brand = brand,
            price=price,
            size = size,
            category=category,  
            image=image,
            image1 = image1,
            image2 = image2,
            image3 = image3,
            stock = stock
        )

        return redirect("/admin")

    return render(request, "upload.html")

def image_display(request):
    images = Imagemodel.objects.all()
    # print(images)
    return render(request, 'homepage.html', {'image': images})

# ----------filter ----------

def searchproduct(request):
    images = Imagemodel.objects.all()
    if request.method == 'POST':
        search_bar = request.POST.get('search')
        if search_bar:
            images = Imagemodel.objects.filter(
                Q(name=search_bar)| Q(brand=search_bar))
            
    return render(request,'homepage.html',{"images":images})

def men_shirt(request):
    men_data = Imagemodel.objects.filter(category='Men',name ='shirt')
    return render(request,'homepage.html', {'images':men_data })


def women_shirt(request):
    women_data = Imagemodel.objects.filter(category='Women',name ='shirt')
    return render(request,'homepage.html', {'images':women_data})

def men_tshirt(request):
    tshirt = Imagemodel.objects.filter(name='tshirt',category='Men')
    return render(request,'homepage.html',{'images' : tshirt})

def women_tshirt(request):
    wtshirt = Imagemodel.objects.filter(name='tshirt',category='Women')
    return render(request,'homepage.html',{'images' : wtshirt})

def pant_display(request):
    pant = Imagemodel.objects.filter(name='pant',category='Men')
    return render(request,'homepage.html',{'images' : pant})

def women_pant(request):
    wpant = Imagemodel.objects.filter(name='pant',category='Women')
    return render(request,'homepage.html',{'images' : wpant})

def kurti_display(request):
    kurti = Imagemodel.objects.filter(name='kurti',category='Women')
    return render(request,'homepage.html',{'images' : kurti})

def watches(request):
    watch = Imagemodel.objects.filter(name='watch')
    return render(request,'homepage.html',{'images' : watch})

def perfume(request):
    perfume = Imagemodel.objects.filter(name='perfume')
    return render(request,'homepage.html',{'images' : perfume})

def glass(request):
    glass = Imagemodel.objects.filter(name='glass')
    return render(request,'homepage.html',{'images' : glass})

def hoodie(request):
    hoodie = Imagemodel.objects.filter(name='hoodie')
    return render(request,'homepage.html',{'images' : hoodie})

def shoe(request):
    shoe = Imagemodel.objects.filter(name='shoe')
    return render(request,'homepage.html',{'images' : shoe})




def product_details(request,pk):
    product = Imagemodel.objects.get(id=pk)
    reviews= Review.objects.filter(product=product)
    return render (request,'product.html',{'product': product,'review':reviews})
    
def order(request,c):
    order = Imagemodel.objects.filter(id=c)
    return render (request,'order.html',{"order":order})

def buy_product(request,b):
    return redirect('address',b)

def address(request,id):
    # order = Order.objects.get(id=id)
    product = Imagemodel.objects.get(id=id)
    cart = Cart.objects.all()
    if request.method == 'POST' :
        name = request.POST['name']
        mobile = request.POST.get('mobile')
        pincode = request.POST.get('pincode')
        house_number = request.POST.get('house_number')
        address = request.POST.get('address')
        town = request.POST.get('town')
        city = request.POST.get('city')
        
        Address.objects.create(
            name = name,
            mobile = mobile,
            pincode = pincode,
            house_number = house_number,
            address = address,
            town = town,
            city = city
        )
        order,created =Order.objects.get_or_create(
        customer = request.user,
        total_amount = product.price
        )
        
        OrderItem.objects.create(
            order = order,
            product = product,
            quantity = 1
        )
        
        return redirect('payment',order.id)
    return render(request,'address.html',{'product':product,'cart':cart})

def address_cart(request):
    cart = Cart.objects.get(user=request.user)
    items = CartItem.objects.filter(cart=cart)
    if request.method == 'POST' :
        order =Order.objects.create(
        customer = request.user,
        total_amount = 0
        )
        
        total = 0
        for item in items :
            OrderItem.objects.create(
                order = order,
                product = item.product,
                quantity = item.quantity
            )
            total += item.product.price * item.quantity 
            order.total_amount = total 
            order.save()
            
        items.delete()
        
        return redirect('payment',order.id)
    return render(request,'address.html',{'items':items})

def payment(request,c):
    # print('working')
    order = Order.objects.get(id=c)
    if request.method == "POST":
        # print('post working')
        
        Payment.objects.create(
            user = request.user,
            order=order,
            payment_type = request.POST.get('payment_type'),
            amount = order.total_amount,
            card_number = request.POST.get('card_number'),
            valid_date = request.POST.get('valid_date'),
            card_username =  request.POST.get('card_username'),
            payment_status = "Success"
        )
        # print('payment saving')
        
        return redirect('view')
    return render(request,'payment.html',{'order':order})


def view(request): 
    return render(request,'view.html')


def review(request,product_id):
    product = Imagemodel.objects.get(id=product_id)
    if request.method == 'POST' :
        user = request.user    
        review_text = request.POST.get('review')
        Review.objects.create(
            user = user,
            product= product,
            review = review_text
        )
        # return redirect('review',product_id=product.id)
    reviews = Review.objects.filter(product=product)
    context = {
            'product':product,
            'review':reviews
        }
    return render (request,'product.html',context)

def add_to_cart(request,product_id):
    product = get_object_or_404(Imagemodel,id = product_id)
    cart, created =Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(
        cart = cart,
        product = product 
    ) 
    
    if not created :
        cart_item.quantity += 1 
        cart_item.save()
    return redirect('cart_page')
    

def cart_page(request):
    cart = Cart.objects.get(user = request.user)
    items = CartItem.objects.filter(cart = cart)
    total = 0
    for item in items :
        total += item.product.price * item.quantity 
    
    return render(request,'cart.html',{'items':items,'total':total}) 

def buy_all(request):
    cart = Cart.objects.get(user=request.user)
    items = CartItem.objects.filter(cart = cart)
    return render (request ,'address.html',{'items':items} )

def my_order(request):
    my_order = Order.objects.filter(customer=request.user)
    print("ORDERS:",my_order)
    return render (request ,'order.html',{'order':my_order}) 
 
 
def admin(request):
    users = User.objects.all()
    order = Order.objects.all()
    product = Imagemodel.objects.all()
    total_exp = Imagemodel.objects.aggregate(total=Sum('price'))['total']
    total_income = Order.objects.aggregate(total=Sum('total_amount'))['total']
    # total_sales = (total_income - total_exp)
    total_order = Order.objects.aggregate(total=Count('id'))
    total_user = User.objects.aggregate(total=Count('username'))
    city = Address.objects.aggregate(total=Count('city',distinct=True))
    total_product = Imagemodel.objects.aggregate(total=Count('name'))
    low_stock = Imagemodel.objects.filter(stock__lt=10).count()
    return render(request,'admin.html',{
        "users":users,
        "order":order,
        "product":product,
        "total_exp":total_exp,
        "total_income":total_income,
        # "total_sales":total_sales,
        "total_order":total_order,
        "total_user" : total_user,
        "city":city,
        "total_product":total_product,
        "low_stock" :low_stock
        })

def adminsignup(request):
    if request.method == 'POST':
        User.objects.create_user(
            username=request.POST['name'],
            password= request.POST['password'],
            email= request.POST['email']
        )
        return redirect('/adminsignin')
    return render(request,'adminsignup.html')  

def adminsignin(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        password = request.POST.get('password')
        
        user = authenticate(request,username = name,password=password)
        if user is not None:
            login(request, user)
            return redirect('/admin')  
        else:
            return render(request,'adminsignin.html')
    
    return render(request,'adminsignin.html')

def admin_logout(request):
    logout(request)
    return redirect('adminsignin')

def deleteproduct(request,id):
    a = Imagemodel.objects.filter(id=id).first()
    a.delete()
    return redirect('/admin')

def updateproduct(request, pk):
    obj = Imagemodel.objects.get(id=pk)

    if request.method == "POST":
        obj.name = request.POST.get("name")
        obj.brand = request.POST.get("brand")
        obj.price = request.POST.get("price")
        obj.size = request.POST.get("size")

        obj.category = request.POST.get("category")

        if request.FILES.get("image"):
            obj.image = request.FILES.get("image")

        if request.FILES.get("image1"):
            obj.image1 = request.FILES.get("image1")

        if request.FILES.get("image2"):
            obj.image2 = request.FILES.get("image2")

        if request.FILES.get("image3"):
            obj.image3 = request.FILES.get("image3")

        obj.stock = request.POST.get("stock")

        obj.save()
        return redirect('/admin')

    return render(request, 'updateproduct.html', {'obj': obj})    

        