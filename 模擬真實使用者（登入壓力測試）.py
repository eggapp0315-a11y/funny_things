import requests
import threading

URL = "http://127.0.0.1:8080/login"

def login_test():
    session = requests.Session()
    for i in range(100):
        data = {
            "username": "vincent",
            "password": "wrong" + str(i)
        }
        session.post(URL, data=data)

threads = []

for i in range(30):  # 30個假使用者同時登入
    t = threading.Thread(target=login_test)
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print("壓力測試完成")