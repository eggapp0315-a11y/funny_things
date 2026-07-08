import requests
import random
import time

# =============================
# 基本設定（改成你的網站）
# =============================
BASE_URL = "https://www.google.com/"
LOGIN_URL = BASE_URL + "/login"
XSS_URL = BASE_URL + "/xss"

# 模擬IP池（配合你的防爆破系統）
FAKE_IPS = [
    "172.16.0.8",
    "8.8.8.8",
    "192.168.1.23",
    "10.0.0.5",
    "45.33.12.99",
    "203.0.113.1"
]


# =============================
# 取得隨機模擬IP
# =============================
def get_fake_ip():
    return random.choice(FAKE_IPS)


def get_headers():
    return {
        "User-Agent": "Security-Lab-Scanner",
        "X-Forwarded-For": get_fake_ip()  # ⭐ 配合你的模擬IP系統
    }


# =============================
# 1️⃣ 登入防爆破測試
# =============================
def brute_force_test():
    print("\n🔐 開始測試：登入防爆破機制")

    for i in range(1, 101):
        headers = get_headers()
        data = {
            "username": "vincent",
            "password": f"wrong{i}"
        }

        try:
            r = requests.post(LOGIN_URL, data=data, headers=headers, timeout=3)

            if "已封鎖" in r.text or "SECURITY ALERT" in r.text:
                print(f"🚨 IP {headers['X-Forwarded-For']} 已被封鎖（防爆破成功）")
            else:
                print(f"嘗試登入 {i}/100 | IP: {headers['X-Forwarded-For']}")

        except Exception as e:
            print("連線失敗:", e)

        time.sleep(0.1)


# =============================
# 2️⃣ XSS 漏洞測試
# =============================
def xss_test():
    print("\n🧪 開始測試：XSS 漏洞")

    payloads = [
        "<script>alert(1)</script>",
        "\"><script>alert(1)</script>",
        "<img src=x onerror=alert(1)>"
    ]

    for payload in payloads:
        headers = get_headers()
        data = {"content": payload}

        r = requests.post(XSS_URL, data=data, headers=headers)

        if payload in r.text:
            print(f"⚠ 可能存在 XSS 漏洞！Payload: {payload}")
        else:
            print(f"✔ 已過濾 XSS: {payload}")


# =============================
# 3️⃣ SQL Injection 測試（簡易）
# =============================
def sqli_test():
    print("\n💉 開始測試：SQL Injection")

    payloads = [
        "' OR 1=1 --",
        "' OR 'a'='a",
        "admin' --"
    ]

    for payload in payloads:
        headers = get_headers()
        data = {
            "username": payload,
            "password": "1234"
        }

        r = requests.post(LOGIN_URL, data=data, headers=headers)

        if "錯誤" not in r.text:
            print(f"⚠ 可能存在 SQL 注入漏洞: {payload}")
        else:
            print(f"✔ SQLi 測試完成: {payload}")


# =============================
# 4️⃣ 隱藏目錄掃描
# =============================
def directory_scan():
    print("\n📂 開始掃描隱藏路徑")

    paths = [
        "admin",
        "users",
        "visit",
        "security",
        "backup",
        "config"
    ]

    for path in paths:
        url = f"{BASE_URL}/{path}"
        headers = get_headers()

        try:
            r = requests.get(url, headers=headers, timeout=3)
            if r.status_code == 200:
                print(f"🚨 發現頁面: /{path}")
            elif r.status_code == 403:
                print(f"🔒 受保護頁面: /{path}")
            else:
                print(f"❌ 不存在: /{path}")
        except:
            print(f"連線失敗: /{path}")


# =============================
# 主程式
# =============================
def main():
    print("🛡 Security Lab 簡易漏洞掃描器")
    print("目標網站:", BASE_URL)

    directory_scan()
    xss_test()
    sqli_test()
    brute_force_test()

    print("\n✅ 掃描完成！")

 # python vincent.py
if __name__ == "__main__":
    main()