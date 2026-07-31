from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required

from .models import Order
from .forms import OrderForm


def home(request):
    """Task 2: simple public home page."""
    return render(request, 'orders/home.html')


# ---------- TASK 4: CREATE ----------
@login_required
def order_create(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form = OrderForm()
    return render(request, 'orders/order_form.html', {'form': form, 'title': 'Add Order'})


# ---------- TASK 5: READ ----------
@login_required
def order_list(request):
    orders = Order.objects.all()
    return render(request, 'orders/order_list.html', {'orders': orders})


# ---------- TASK 6: UPDATE ----------
@login_required
def order_edit(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        form = OrderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            return redirect('order_list')
    else:
        form = OrderForm(instance=order)
    return render(request, 'orders/order_form.html', {'form': form, 'title': 'Edit Order'})


# ---------- TASK 7: DELETE ----------
@login_required
def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order.delete()
        return redirect('order_list')
    return render(request, 'orders/order_confirm_delete.html', {'order': order})


# ---------- TASK 8: SIGNUP & LOGIN ----------
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'orders/signup.html', {'form': form})


def login_view(request):
    error = None
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('order_list')
            else:
                error = "Invalid username or password."
        else:
            error = "Invalid username or password."
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form, 'error': error})


# ---------- TASK 9: LOGOUT ----------
def logout_view(request):
    logout(request)
    return redirect('login')
