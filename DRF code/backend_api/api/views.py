from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
@csrf_exempt
def home(request):
    headers = request.headers
    print("Headers:", headers)
    
    # Example of returning a simple JSON response
    post_data = request.body
    print("Post Data:", post_data)
     
    return JsonResponse({"message": "Welcome to the API!"})
