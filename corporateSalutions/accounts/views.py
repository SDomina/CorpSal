from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import get_user_model
from products.models import Product  

User = get_user_model()


# ---------------------------
# AUTH VIEWS
# ---------------------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})
    return render(request, 'accounts/login.html')


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


# ---------------------------
# DASHBOARD
# ---------------------------
@login_required
def dashboard(request):
    products = Product.objects.all()
    is_admin_user = request.user.role == 'admin'
    return render(request, 'products/dashboard.html', {
        'products': products,
        'is_admin': is_admin_user
    })


# ---------------------------
# PRODUCT CRUD (Admin only)
# ---------------------------
def is_admin(user):
    return user.role == 'admin'


