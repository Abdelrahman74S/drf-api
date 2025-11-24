from django.urls import path
from . import views

urlpatterns = [
    # Product URLs
    # path('products/', views.product_list, name='product-list'),
    # path('products/<int:pk>/', views.product_detail, name='product-detail'),    
    path("products/", views.ProductListAPIView.as_view(), name="ProductList"),
    path("products/<int:pk>/", views.ProductDetailAPIView.as_view(), name="ProductDetail"),
    
    
    # Order URLs
    # path('orders/', views.Order_list, name='order-list'),
    # path('orders/<uuid:pk>/', views.Order_detail, name='order-detail'),
    path("orders/", views.OrderListAPIView.as_view(), name="OrderList"),
    path("orders/<uuid:pk>/", views.OrdertDetailAPIView.as_view(), name="OrderDetail"),    
    # Product Info URL
    path('products/info/', views.product_info, name='product-info'),
]



