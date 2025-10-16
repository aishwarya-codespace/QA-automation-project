import requests
import time

BASE_URL = "http://127.0.0.1:5000"

def test_login_api():
    payload = {"username": "Aishwarya", "password": "1234"}
    response = requests.post(f"{BASE_URL}/login", data=payload)
    # data = response.json()
    
    assert response.status_code == 200
    # assert "dashboard" in response.text
    time.sleep(5)
    
    
def test_register_api():
    payload = {
        "username":"Raju",
        "email":"raju@gmail.com",
        "password":"222"
    }
    response = requests.post(f"{BASE_URL}/register",data = payload)
    assert response.status_code in[200,302]
    time.sleep(5)