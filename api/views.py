from django.shortcuts import get_object_or_404
from api.serializers import (
    ProductSerializer ,
    OrderSerializer , OrderItemSerializer,
    ProdcutInfoSerializer
    )
from api.models import product ,Order , OrderItem
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Max
from rest_framework import generics
# Create your views here.

class ProductListAPIView(generics.ListCreateAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer

class ProductDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
    lookup_field_kwarg = 'product_pk'

# @api_view(['GET'])
# def product_list(request):
#     prodects = product.objects.all()
#     serializer = ProductSerializer(prodects, many=True)
#     return Response(serializer.data)

# @api_view(['GET'])
# def product_detail(request, pk):
#     product_instance = get_object_or_404(product, pk=pk)
#     serializer = ProductSerializer(product_instance)
#     return Response(serializer.data)

# @api_view(['GET'])
# def Order_list(request):
#     orders = Order.objects.prefetch_related(
#         'items__product'
#     ).all()
#     # orders = Order.objects.all()
#     serializer = OrderSerializer(orders, many=True)
#     return Response(serializer.data)


# @api_view(['GET'])
# def Order_detail(request, pk):
#     Order_instance = get_object_or_404(Order, pk=pk)
#     serializer = OrderSerializer(Order_instance)
#     return Response(serializer.data)


class OrderListAPIView(generics.ListCreateAPIView):
    queryset = Order.objects.prefetch_related('items__product')
    serializer_class = OrderSerializer
    
class OrdertDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    lookup_url_kwarg = 'order_pk'


@api_view(['GET'])
def product_info(request):
    products = product.objects.all()
    serializer = ProdcutInfoSerializer({
        "product": products,
        "count": products.count(),
        "max_price": products.aggregate(max_price=Max('price'))['max_price']
    })
    return Response(serializer.data)