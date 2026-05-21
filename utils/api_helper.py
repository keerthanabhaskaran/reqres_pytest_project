import requests
from config import BASE_URL, HEADERS

def get(endpoint):
    """Send GET request"""
    url = f"{BASE_URL}{endpoint}"
    response = requests.get(url, headers=HEADERS)
    return response

def post(endpoint, payload):
    """Send POST request"""
    url = f"{BASE_URL}{endpoint}"
    response = requests.post(url, json=payload, headers=HEADERS)
    return response

def put(endpoint, payload):
    """Send PUT request"""
    url = f"{BASE_URL}{endpoint}"
    response = requests.put(url, json=payload, headers=HEADERS)
    return response

def delete(endpoint):
    """Send DELETE request"""
    url = f"{BASE_URL}{endpoint}"
    response = requests.delete(url, headers=HEADERS)
    return response