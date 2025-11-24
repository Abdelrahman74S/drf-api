from rest_framework import serializers
from .models import product, Order, OrderItem

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = product
        fields = (
            'id',
            'name', 
            # 'description', 
            'price', 
            'stock', 
        )
        
    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price cannot be negative")
        return value
    
    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("Stock cannot be negative")
        return value

class OrderItemSerializer(serializers.ModelSerializer):
    prudact_name = serializers.CharField(source='product.name')
    prudact_price = serializers.DecimalField(
        source='product.price',
        decimal_places=2,
        max_digits=10
        )
   
    class Meta:
        model = OrderItem
        fields = (
            'prudact_name',
            'prudact_price',
            'quantity',
            'item_subtotal',
        )
    
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()
    
    class Meta:
        model = Order
        fields = (
            'order_id',
            'user',
            'items',
            'total_price',
            'status',
            'created_at',
        )
        
    def get_total_price(self, obj):
        order_items = obj.items.all()
        return sum([item.item_subtotal for item in order_items])


class ProdcutInfoSerializer(serializers.Serializer):
    product = ProductSerializer(many=True)
    count = serializers.IntegerField()
    max_price = serializers.FloatField()