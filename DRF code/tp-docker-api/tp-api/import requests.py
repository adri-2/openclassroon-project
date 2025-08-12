import requests

url = "https://public-api.easyship.com/2024-09/item_categories"

headers = {
    "accept": "application/json",
    "authorization": "Bearer prod_ggPvzOiWlvYgXeALc0rtXevc1ByxYKNWjjQkORXN5D0="
}

response = requests.get(url, headers=headers)

donnees = response.json()  # Convertit en dict/liste Python
print(donnees['item_categories'][0].keys())
# for categorie in donnees:
#     print(categorie["name"])  # Ou la clé correspondante selon l’API
