import json

from django.http import JsonResponse
# from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Product


# Create your views here.
@csrf_exempt
def home(request):
    headers = request.headers
    params = request.GET.get('q')
    if request.method == 'POST':
        print('POST request received')
        post_data = request.body
        print(headers)
        print('-------------------')
        print(params)
        print('-------------------')
        print(post_data)
        print('-------------------')
        data = json.loads(post_data)
        print(data)
        name = data.get('name')
        description = data.get('description')   
        price = data.get('price')
        product = Product.objects.create(name=name, description=description, price=price)
        return JsonResponse({
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'price': product.price
        }
                        )
    products = Product.objects.all()
    data =[{
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'price': product.price
        } for product in products]
    

    return JsonResponse(data,safe=False)