from django.urls import path
from . import views

app_name = 'store'

urlpatterns = [
    # Phase 1 & 2 Routes
    path('', views.home_view, name='home'),
    path('products/', views.product_list_view, name='product_list'),
    path('category/<slug:category_slug>/', views.product_list_view, name='category_products'),
    path('product/<str:product_id>/', views.product_detail_view, name='product_detail'),
    path('search/', views.search_view, name='search'),

    # Phase 3 Shopping Flow Routes
    path('cart/', views.cart_view, name='cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('order-confirmed/', views.order_confirmed_view, name='order_confirmed'),
    path('track-order/', views.track_order_view, name='track_order'),
    path('track-order/<str:order_id>/', views.track_order_view, name='track_order_detail'),
    path('orders/', views.orders_history_view, name='orders_history'),
    path('account/', views.account_view, name='account'),
    path('support/', views.support_view, name='support'),
]
