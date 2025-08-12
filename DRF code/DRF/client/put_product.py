import requests

endpoint = "http://localhost:8000/api/product/3/"

data = {
    'name': '3ananas',   
    'description': '3This is a sample product.',
    'price': 319.99,
    'email': 'home@gmail.com'
}

response = requests.put(endpoint, json=data)
# response = requests.put(endpoint)
print(response.json())
print(response.status_code)