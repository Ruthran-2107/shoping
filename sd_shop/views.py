from django.shortcuts import render
from .models import *
from django.contrib import messages
from django.shortcuts import redirect
from django.http import HttpResponse
from .form import customsUserform
from django.contrib.auth import authenticate,login,logout
from django.http import JsonResponse
import json


def home(request):
    produts=product.objects.filter(trending=1)
    return render(request,"sd_shop/index.html",{'produts':produts})


def remove_fav(request,fid):
    favitem=favourits.objects.get(id=fid)
    favitem.delete()
    return redirect("/fav_view")

def fav_view(request):
    if request.user.is_authenticated:
           fav_page=favourits.objects.filter(user=request.user)
           return render(request,"sd_shop/fav.html",{'fav_page':fav_page})
    else:
        return redirect("/")


def fav_page(request):
    # AJAX check
    if request.headers.get('X-Requested-With') != 'XMLHttpRequest':
        return JsonResponse({'status': 'Invalid access'}, status=400)

    # Login check
    if not request.user.is_authenticated:
        return JsonResponse({'status': 'Login to add favourite'}, status=401)

    try:
        # ✅ Correct way to read JSON
        data = json.loads(request.body)
        product_id = int(data.get('pid'))

        # Get product
        product_obj = product.objects.get(id=product_id)

        # Check already exists
        if favourits.objects.filter(user=request.user, Product=product_obj).exists():
            return JsonResponse({'status': 'Product already in favourites'}, status=200)

        # Create favourite
        favourits.objects.create(
            user=request.user,
            Product=product_obj
        )

        return JsonResponse({'status': 'Product added to favourites'}, status=200)

    except product.DoesNotExist:
        return JsonResponse({'status': 'Product not found'}, status=404)

    except Exception as e:
        return JsonResponse({'status': str(e)}, status=500)


def remove_cart(request,cid):
    cartitem=Cart.objects.get(id=cid)
    cartitem.delete()
    return redirect("/cart")


def cart_page(request):
       if request.user.is_authenticated:
           cart=Cart.objects.filter(user=request.user)
           return render(request,"sd_shop/cart.html",{'cart':cart})
       else:
           return redirect("/")



def add_to_cart(request):

    # AJAX check
    if request.headers.get('X-Requested-With') != 'XMLHttpRequest':
        return JsonResponse({'status': 'Invalid access'}, status=400)

    # POST check
    if request.method != "POST":
        return JsonResponse({'status': 'Invalid method'}, status=405)

    # Login check
    if not request.user.is_authenticated:
        return JsonResponse({'status': 'Login to add cart'}, status=401)

    try:
        data = json.loads(request.body)

        products_qty = int(data.get('product_qty'))
        product_id = int(data.get('pid'))

        product_obj = product.objects.get(id=product_id)

        # Already in cart?
        if Cart.objects.filter(user=request.user, Product=product_obj).exists():
            return JsonResponse({'status': 'Product already in cart'}, status=200)

        # Stock check
        if product_obj.quantity >= products_qty:
            Cart.objects.create(
                user=request.user,
                Product=product_obj,
                products_qty=products_qty
            )
            return JsonResponse({'status': 'Product added to cart'}, status=200)
        else:
            return JsonResponse({'status': 'Product not available'}, status=200)

    except product.DoesNotExist:
        return JsonResponse({'status': 'Product not found'}, status=404)

    except Exception as e:
        return JsonResponse({'status': str(e)}, status=500)


def logout_page(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request,'Logged out successfully')
        return redirect("/")


def login_page(request):
    if request.user.is_authenticated:
         return redirect("/")
    else:
        if request.method=='POST':
            name=request.POST.get('username')
            password=request.POST.get('pass')
            user=authenticate(request,username=name,password=password)
            if user is not None:
                login(request,user)
                messages.success(request,'Logged in Successfully ')
                return redirect("/")
            else:
                messages.error(request,'Invalid username or password')
                return redirect("login")
    return render(request,"sd_shop/login.html")

def signup(request):
    form=customsUserform()
    if request.method=='POST':
        form=customsUserform(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Successfully signin ')
            return redirect("login")
    return render(request,"sd_shop/signup.html" ,{'form':form})

def collection(request):
    catagory=categeroy.objects.filter(status=0)
    
    return render(request,"sd_shop/collection.html",{'catagory':catagory})


def collectionView(request,name):
    if(categeroy.objects.filter(name=name,status=0)):
        produts=product.objects.filter(catageroy__name=name)
        return render(request,"sd_shop/Products/product.html",{'produts':produts,'categeroy':name})
    else:
        messages.warning(request,"No such catageroy found")
        return redirect('collection')



def product_details(request,cname,pname):
    if(categeroy.objects.filter(name=cname,status=0)):
        if(product.objects.filter(name=pname,status=0)):
            products=product.objects.filter(name=pname,status=0).first()
            return render(request,"sd_shop/Products/product_details.html",{'products':products})
        else:
            messages.warning(request,"No such catageroy found")
            return redirect('collection')
    else:
        messages.warning(request,"No such catageroy found")
        return redirect('collection')
     
    