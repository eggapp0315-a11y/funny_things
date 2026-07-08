import requests
import threading
import time
import signal
import sys

def stop_handler(sig, frame):
    print("🛑 壓力測試已手動停止")
    sys.exit(0)

signal.signal(signal.SIGINT, stop_handler)

URL = "http://127.0.0.1:8080/login"
THREADS = 10     # 同時請求數（可改）
REQUESTS = 20000  # 每個執行緒請求次數

success = 0
fail = 0

def attack():
    global success, fail
    for _ in range(REQUESTS):
        try:
            data = {
                "username": "test",
                "password": "1234"
            }
            r = requests.post(URL, data=data, timeout=3)

            if r.status_code == 200:
                success += 1
            else:
                fail += 1

        except:
            fail += 1

threads = []

start = time.time()

for i in range(THREADS):
    t = threading.Thread(target=attack)
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end = time.time()

print("====== 壓力測試結果 ======")
print(f"總請求數: {THREADS * REQUESTS}")
print(f"成功請求: {success}")
print(f"失敗請求: {fail}")
print(f"耗時: {round(end - start, 2)} 秒")
print(f"每秒請求數(RPS): {round((THREADS * REQUESTS)/(end - start), 2)}")