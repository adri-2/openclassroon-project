from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from api.models import Product
from api.serializer import ProductSerializer, ProductSerializer2


@api_view(["GET", "POST", "PUT", "DELETE", "PATCH"])
def product_api_view(request, pk=None, *args, **kwargs):
    if request.method == "GET":
        # if pk is not None:
        if pk is not None:
            product = get_object_or_404(Product, pk=pk)
            serializer = ProductSerializer2(product)
            return Response(serializer.data, status=status.HTTP_200_OK)
        products = Product.objects.all()
        # data = [{"id": product.id, "name": product.name, "description": product.description, "price": product.price} for product in products]
        serializer = ProductSerializer2(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    if request.method == "POST":
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            product = Product.objects.create(**serializer.validated_data)
            return Response(
                ProductSerializer(product).data, status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == "PUT":
        if pk is None:
            return Response(
                {"error": "Product ID is required for update."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        product = get_object_or_404(Product, pk=pk)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == "DELETE":
        if pk is None:
            return Response(
                {"error": "Product ID is required for deletion."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        return Response(
            {"message": "Product deleted successfully"},
            status=status.HTTP_204_NO_CONTENT,
        )

    if request.method == "PATCH":
        if pk is None:
            return Response(
                {"error": "Product ID is required for push."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        product = get_object_or_404(Product, pk=pk)
        serializer = ProductSerializer(product, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
