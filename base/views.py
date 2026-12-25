from django.shortcuts import render,redirect
from .models import *
from django.db.models import Q
from django.contrib.auth.decorators import login_required
# Create your views here.
def home(request):
    if request.user.is_authenticated:
        cartproducts_count = CartModel.objects.filter(host = request.user).count()
    else:
        cartproducts_count = False
    print(request.method)
    print(request.GET)

    #search operation
    no_match = False
    trend = False
    offer = False
    if 'q' in request.GET:
        q = request.GET['q']
        all_products = Products.objects.filter(Q(pname__icontains = q) | Q(pdesc__icontains = q))
        #print(all_products)  #<QuerySet []
        #print(len(all_products)) #0
        if len(all_products) == 0:
            no_match=True
            
    #category
    elif 'cat' in request.GET:
        cat = request.GET['cat']
        all_products = Products.objects.filter(pcategory=cat)
    #trending
    elif 'trending' in request.GET:
        all_products = Products.objects.filter(trending = True)
        trend = True
    #offer
    elif 'offer' in request.GET:
        all_products = Products.objects.filter(offer = True)
        offer = True
    else:
        all_products = Products.objects.all()

    category = []   #to get items in terminal in list format
    a = Products.objects.all()
    for i in a:
        #print(i.pcategory)
        if i.pcategory not in category:   #['Mobile', 'ground', 'football', 'laptop', 'Clothes', 'Perfume', 'Skin care'] after removing duplicates
            category+=[i.pcategory]
    #print(category)


    return render(request,'home.html',{'all_products':all_products,'no_match':no_match,'category':category,'cartproducts_count':cartproducts_count,'trend':trend,'offer':offer})

@login_required(login_url='login_')
def addtocart(request,id):
    product = Products.objects.get(id=id)  #get will object instance
    try:
        cp = CartModel.objects.get(pname=product.pname,host=request.user)
        cp.quantity+=1
        cp.totalprice+=product.price
        cp.save()
        return redirect('cart')
    except:
        CartModel.objects.create(
            pname = product.pname,
            price = product.price,
            pcategory = product.pcategory,
            quantity = 1,
            totalprice = product.price,
            host = request.user
        )
        return redirect('cart')

@login_required(login_url='login_')
def cart(request):
    cartproducts_count = CartModel.objects.filter(host = request.user).count()
    #print(cartproducts_count)
    cartproducts = CartModel.objects.filter(host=request.user)
    TA = 0
    for i in cartproducts:
        #print(i.totalprice)
        TA+=i.totalprice
    #print(TA)
    return render(request,'cart.html',{'cartproducts':cartproducts,'TA':TA,'search_bar':True,'cartproducts_count':cartproducts_count})

def remove(request,id):
    data = CartModel.objects.get(id=id)
    data.delete()
    return redirect('cart')

def increment(request,id):
    cproduct = CartModel.objects.get(id=id)
    print(cproduct.quantity,cproduct.totalprice)
    cproduct.quantity+=1
    cproduct.totalprice+=cproduct.price
    cproduct.save()
    return redirect('cart')

def decrement(request,id):
    cproduct = CartModel.objects.get(id=id)
    if cproduct.quantity>1:
        cproduct.quantity-=1
        cproduct.totalprice-=cproduct.price
        cproduct.save()
    else:
        cproduct.delete()
    return redirect('cart')