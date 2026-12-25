from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from base.models import *

# Create your views here.
def login_(request):
    if request.method == 'POST':
        a = request.POST['username']
        b = request.POST['password']
        u = authenticate(username = a,password = b)
        if u:
            login(request,u)
            return redirect('home')
        else:
            return render(request,'login_.html',{'status':'username or password are invalid'})
    return render(request,'login_.html',{'search_bar':True})

def register(request):
    if request.method == 'POST':
        a = request.POST['fname']
        b = request.POST['lname']
        c = request.POST['email']
        d = request.POST['username']
        e = request.POST['password']
        try:
            v= User.objects.get(username=d)
            return render(request,'register.html',{'status':'username already exists'})
        except:
            u = User.objects.create(
            first_name = a,
            last_name = b,
            email = c,
            username = d,
            )
            u.set_password(e)
            u.save()
    return render(request,'register.html',{'search_bar':True})

@login_required(login_url='login_')
def profile(request):
    cartproducts_count = CartModel.objects.filter(host = request.user).count()
    return render(request,'profile.html',{'search_bar':True,'cartproducts_count': cartproducts_count})

@login_required(login_url='login_')
def logout_(request):
    logout(request)
    return redirect('login_')

@login_required(login_url='login_')
def reset_pass(request):
    if request.method == 'POST':
        if 'oldpasw' in request.POST:
            a = request.POST['oldpasw']
            auth = authenticate(username=request.user.username,password=a)
            if auth:
                return render(request,'reset_pass.html',{'new_pass':True})
            else:
                return render(request,'reset_pass.html',{'wrong':True})
        if 'newpasw' in request.POST:
            b=request.POST['newpasw']
            if request.user.check_password(b):
                return render(request,'reset_pass.html',{'same':True})
            request.user.set_password(b)
            request.user.save()
            return redirect('login_')
    return render(request,'reset_pass.html',{'search_bar':True})

def forget_pass(request):
    if request.method == 'POST':
        u = request.POST['username']
        try:
            a = User.objects.get(username=u)
            request.session['fp_user']=a.username
            return redirect('new_password')
        except:
            return render(request,'forget_pass.html',{'error':True})
    return render(request,'forget_pass.html',{'search_bar':True})

def new_password(request):
    username = request.session.get('fp_user')
    if username is None:
        return redirect('forget_pass')
    user = User.objects.get(username=username)
    if request.method == 'POST':
        new = request.POST['password']
        if user.check_password(new): 
            return render(request,'new_password.html',{'error':True})
        user.set_password(new)
        user.save()
        del request.session['fp_user']
        return redirect('login_')
    return render(request,'new_password.html',{'search_bar':True})

#write the logic for register login_ profile logout_ reset forgot 
#srija3--123
#srija4--1234  #admin-1234

def support(request):
    return render(request,'support.html')

def knowus(request):
    return render(request,'knowus.html')