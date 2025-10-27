from django.urls import path
# from django.contrib import path
from . import views 
from web.views import tops
urlpatterns = [
    path('', views.Base, name='Base'),
    path('tops/', views.tops , name='tops'),
    path('register/tops/product/<int:pk>/', views.product_detail, name='product_detail'),
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('cart/', views.cart, name='cart'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
]
