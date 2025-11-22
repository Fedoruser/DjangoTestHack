#  view авторизации

from django.shortcuts import render,redirect
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm

from accounts.forms import CustomUserCreatioForm

def home_view(request):
    return render(request,'home.html')


def registration_vew(request):
    if request.method == 'POST':
        form = CustomUserCreatioForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('home')
    else:
        form = CustomUserCreatioForm()
    
    return render(request,'auth/registration.html',{'form':form})                





def login_view(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data = request.POST)
        if form.is_valid():
            user= form.get_user()
            login(request,user)
            return redirect('home')
        
    else:
        form = AuthenticationForm()
        
    return render(request,'auth/login.html',{'form':form})



from django.shortcuts import redirect

def accept_cookies(request):
    response = redirect(request.META.get('HTTP_REFERER', 'home'))
    response.set_cookie('cookies_accepted', 'yes', max_age=60*60*24*365)  
    return response

    