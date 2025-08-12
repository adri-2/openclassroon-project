import requests

endpoint = "http://127.0.0.1:8000/api/"

def test_home():
    response = requests.get(endpoint)
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the API!"}
    
def test_post_data():
    response = requests.post(endpoint, data={"key": "value"})
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the API!"}    
    
    
# test_home()  
test_post_data()  