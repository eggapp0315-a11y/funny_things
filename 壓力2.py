import requests
import random

url = "http://127.0.0.1:8080/"

for i in range(2000000):
    fake_ip = f"192.168.1.{random.randint(1,254)}"

    headers = {
        "X-Forwarded-For": fake_ip
    }

    data = {
        "username": "admin",
        "password": "wrong"
    }

    requests.post(url, headers=headers, data=data)