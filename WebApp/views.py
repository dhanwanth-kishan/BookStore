from django.shortcuts import render,redirect
from WebApp.models import *
from django.contrib import messages
from BookApp.models import ProductData, CategoryData
import razorpay
# Create your views here.
def home_page(request):
    books=ProductData.objects.all()
    category=CategoryData.objects.all()
    return render(request,'home-page.html',{'books':books,'category':category})

def contact_us(request):
    category=CategoryData.objects.all()
    return render(request,'contact-us.html',{'category':category})
def all_products(request):
    books=ProductData.objects.all()
    category=CategoryData.objects.all()
    return render(request,'all-products.html',{'books':books,'category':category})

def filtered_products(request,cat_name):
    filtered_product=ProductData.objects.filter(CategoryName=cat_name)
    return render(request,'filtered-products.html',{'filtered_product':filtered_product})

def single_product(request,pro_id):
    product=ProductData.objects.get(id=pro_id)
    categories=CategoryData.objects.all()
    return render(request,'single-product.html',{'product':product,'categories':categories})

def signin_signout(request):
    return render(request,'signin-signout.html')

def save_user(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        email=request.POST.get('email')
        confirm_password=request.POST.get('confirm_password')
        obj1=UserRegistration(Username=username,Password=password,Confirm_Password=confirm_password,Email=email) 
        obj1.save()
        return redirect(signin_signout)
    
def login_fn(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        if UserRegistration.objects.filter(Username=username,Password=password).exists():
            request.session['username']=username
            request.session['password']=password
            messages.success(request,"Successfully logged in")
            return redirect(home_page)
        else:
            messages.error(request,'invalid credentials')
            return redirect(signin_signout)
    else:
        return redirect(signin_signout)

def logout_fn(request):
    del request.session['username']
    del request.session['password']
    
    messages.success(request,"Successfully Logged out ")
    return redirect(home_page)

def cart(request):
    category=CategoryData.objects.all()
    cart=CartData.objects.filter(username=request.session['username'])
    sub_total=0
    shipping_charge=0
    total_amount=0
    for i in cart:
        sub_total+=i.total
        if sub_total>100000:
            shipping_charge=0
        elif sub_total>50000:
            shipping_charge=100

        else:
            shipping_charge=250
        total_amount=sub_total+shipping_charge

    return render(request,'cart.html',{'category':category,'cart':cart,'sub_total':sub_total,'sub_total':sub_total,'shipping_charge':shipping_charge,'total_amount':total_amount})



def save_to_cart(request):
    if request.method=="POST":
        uname=request.POST.get('uname')
        pname=request.POST.get('productname')
        qty=request.POST.get('qty')
        price=request.POST.get('price')
        total=request.POST.get('total')
        obj2=CartData(username=uname,product_name=pname,qty=qty,price=price,total=total)
        obj2.save()
        
        messages.success(request,"Item added to cart successfully")
        return redirect(cart)
    

def checkout(request):
    category=CategoryData.objects.all()
    cart=CartData.objects.filter(username=request.session['username'])
    sub_total=0
    shipping_charge=0
    total_amount=0
    for i in cart:
        sub_total+=i.total
        if sub_total>100000:
            shipping_charge=0
        elif sub_total>50000:
            shipping_charge=100

        else:
            shipping_charge=250
        total_amount=sub_total+shipping_charge

    return render(request,'checkout.html',{'category':category,'cart':cart,'sub_total':sub_total,'total_amount':total_amount,})

def help(request):
    return render(request,'help.html')

def support(request):
    return render(request,'support.html')

def about_us(request):
    return render(request,'about-us.html')

def delete(request):
    data=CartData.objects.filter(username=request.session['username'])
    data.delete()
    messages.success(request,'Item successfully removed')
    return redirect(cart)


def payment(request):
    category=CategoryData.objects.all()
    customer=BillingData.objects.order_by('-id').first()
    pay=customer.Total_Price
    amount=int(pay*100)
    pay_str=str(amount)
    if request.method=="POST":
        order_currency="INR"
        client=razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT','VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment=client.order.create({
        'amount':amount,
        'currency':order_currency,

    })
    return render(request,'payment.html',{'category':category,
                                          'pay_str':pay_str,
                                          'amount':amount})




def save_to_bill(request):
    if request.method=="POST":
        fname=request.POST.get('fname')
        uname=request.POST.get('uname')
        email=request.POST.get('email')
        total=request.POST.get('total')
        mobile=request.POST.get('mobile')
        place=request.POST.get('place')
        post_code=request.POST.get('post')
        message=request.POST.get('message')
        obj2=BillingData(Username=uname,Fname=fname,Email=email,Mobile=mobile,Place=place,Post_Code=post_code,Message=message,Total_Price=total)
        obj2.save()
        return redirect(cart)