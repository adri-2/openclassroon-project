from rest_framework import serializers

from api.models import Product


class ProductSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(write_only=True, required=False)
    class Meta:
        model = Product
        fields = "__all__"
        read_only_fields = ['created_at', 'updated_at']
        
    def create(self, validated_data):
        email = validated_data.pop('email')
        print('email', email)
        return super().create(validated_data)


class ProductSerializer2(serializers.Serializer):
    # id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=100)
    description = serializers.CharField(max_length=255)
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
