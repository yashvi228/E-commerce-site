from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login
from django.contrib import messages
from .forms import CustomUserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from .models import Product  
from django.contrib import messages
from .models import Cart, CartItem 

def add_to_cart(request, product_id):
    # For now, just show a success message
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    # Add item to cart
    cart_item, created = CartItem.objects.get_or_create(
        cart=cart, 
        product=product,
        defaults={'quantity': 1}
    )
    
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    messages.success(request, f'Added {product.name} to cart!')
    return redirect('product_detail', pk=product_id)

def Base(request):
    return render(request, 'Base.html')

def tops(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'tops.html', context)

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('Base') 
    else:
        form = AuthenticationForm()
    return render(request, 'Registration/login.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, 'Registration successful! Welcome.')
            return redirect('Base')
        else:
            messages.error(request, 'Registration failed. Please check the form for errors.')
    else:
        form = CustomUserCreationForm()
    return render(request, 'Register.html', {'form': form})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})

def cart(request):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
        cart_items = cart.cartitem_set.all()
    else:
        cart_items = []
        
    
    context = {'cart_items': cart_items}
    return render(request,'cart.html')
def remove_from_cart(request, item_id):
    if not request.user.is_authenticated:
        return redirect('login')
    
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    product_name = cart_item.product.name
    cart_item.delete()
    
    messages.success(request, f"Removed {product_name} from your cart")
    return redirect('cart')
