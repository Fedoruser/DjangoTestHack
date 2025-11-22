# view курсов

from django.shortcuts import render,redirect
from orders.forms import OrdersForm
from .models import Orders
from django.contrib.auth.decorators import login_required

@login_required
def create_order_view(request):
    if request.method == 'POST':
        form = OrdersForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.user = request.user
            course.save()
            return redirect('my_course')
    else:
        form = OrdersForm()
    return render (request,'orders/createOrders.html',{'form':form})                



def all_order_view(request):
    course = Orders.objects.filter(user=request.user)
    return render (request,'orders/listOrders.html',{'course':course})             

from django.views.decorators.http import require_POST

@require_POST
def add_review(request, order_id):
    order = Orders.objects.get(id=order_id, user=request.user)
    review_text = request.POST.get('review_text', '').strip()
    if review_text:
        order.review_text = review_text
        order.save()
    return redirect('my_course')  
