from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, ProductLog
from .forms import ProductForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required, user_passes_test



def is_admin(user):
    return user.is_superuser

@login_required
def dashboard(request):
    products = Product.objects.all()
    is_admin_user = request.user.role == 'admin'
    return render(request, 'products/dashboard.html', {
        'products': products,
        'is_admin': is_admin_user
    })

@login_required
@user_passes_test(is_admin)
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save() 
            ProductLog.objects.create(product=product, user=request.user, action='create')
            return redirect('dashboard')
    else:
        form = ProductForm()
    return render(request, 'products/product_form.html', {
        'title': 'Add Product',
        'form': form
    })



@login_required
@user_passes_test(is_admin)
def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            ProductLog.objects.create(product=product, user=request.user, action='update')
            return redirect('dashboard')
    else:
        form = ProductForm(instance=product)  

    return render(request, 'products/product_form.html', {
        'title': 'Edit Product',
        'form': form
    })


@login_required
@user_passes_test(is_admin)
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        ProductLog.objects.create(product=product, user=request.user, action='delete')
        product.delete()
        return redirect('dashboard')
    return render(request, 'products/product_confirm_delete.html', {'product': product})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')