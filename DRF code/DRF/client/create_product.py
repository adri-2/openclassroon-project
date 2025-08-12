import requests

endpoint = "http://localhost:8000/api/product/"

data = {
    'name': 'ananas',   
    'description': 'This is a sample product.',
    'price': 19.99,
    'email': 'home@gmail.com'
}

response = requests.post(endpoint, json=data)
# response = requests.get(endpoint)
print(response.json())
print(response.status_code)