from rest_framework import serializers
from .models import Product, Discount, Cart


class DiscountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Discount
        fields = '__all__'

    def validate(self, attrs):
        """
        Check if the discount already exists for the given quantity.
        """
        product = attrs.get('product')
        quantity = attrs.get('quantity')

        # Check if a discount already exists for the given product and quantity
        existing_discounts = Discount.objects.filter(product=product, quantity=quantity)

        if existing_discounts.exists():  # If there are any discounts that match the product and quantity
            raise serializers.ValidationError(
                f"Discount already exists for this product with quantity {quantity}."
            )

        return attrs


class ProductSerializer(serializers.ModelSerializer):
    discount = DiscountSerializer(read_only=True, default=None)

    class Meta:
        model = Product
        fields = ["id", "name", "price", "discount"] 


class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = '__all__'
