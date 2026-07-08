import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

# ====== 目標 ======
BASE_URL = input("輸入目標網址: ").strip()

visited = set()
found_urls = set()

# ====== 強化字典（CTF用）======
DIR_WORDLIST = [
    "admin", "users", "login", "dashboard",
    "backup", "test", "dev", "secret",
    "visit", "security", "xss", "api",
    "sqli", "debug", "config", "hidden",
    "upload", "files", "data", "private",
    "phish", "phish_logs"
]

HEADERS = {
    "User-Agent": "CTF-Scanner"
}


# ====== 同網域判斷 ======
def is_same_domain(url):
    return urlparse(url).netloc == urlparse(BASE_URL).netloc


# ====== 爬蟲（強化版）======
def scan_page(url):
    if url in visited:
        return
    visited.add(url)

    try:
        res = requests.get(url, headers=HEADERS, timeout=3, allow_redirects=True)
        status = res.status_code

        print(f"[{status}] 掃描: {url}")
        found_urls.add((url, status))

        # ⭐ 顯示 redirect
        if res.history:
            for r in res.history:
                print(f"[{r.status_code}] 跳轉: {r.url} → {res.url}")
                found_urls.add((res.url, res.status_code))

        # ⭐ 解析 HTML
        if status == 200:
            soup = BeautifulSoup(res.text, "html.parser")

            # 🔗 抓 a + form
            for link in soup.find_all(["a", "form"]):
                if link.name == "a":
                    href = link.get("href")
                else:
                    href = link.get("action")

                if href:
                    full_url = urljoin(url, href)
                    if is_same_domain(full_url):
                        scan_page(full_url)

    except Exception:
        print(f"[錯誤] {url}")


# ====== 目錄爆破 ======
def dir_bruteforce():
    print("\n=== 目錄爆破 ===")
    for word in DIR_WORDLIST:
        url = f"{BASE_URL}/{word}"
        try:
            res = requests.get(url, headers=HEADERS, timeout=2)
            if res.status_code in [200, 301, 302, 403]:
                print(f"[發現] {url} -> {res.status_code}")
                found_urls.add((url, res.status_code))
        except:
            pass


# ====== Header Bypass ======
def header_bypass_test():
    print("\n=== Header 繞過測試 ===")

    headers = {
        "X-Admin": "true",
        "User-Agent": "CTF-Bypass"
    }

    paths = ["visit", "users", "phish_logs"]

    for path in paths:
        url = f"{BASE_URL}/{path}"
        try:
            res = requests.get(url, headers=headers, allow_redirects=True)
            print(f"[Header] {url} -> {res.status_code}")
            if res.status_code == 200:
                print(f"⚠ 發現繞過: {url}")
                found_urls.add((url + " (bypass)", 200))
        except:
            pass


# ====== SQLi 入口掃描 ======
def param_scan():
    print("\n=== 參數掃描（SQLi入口）===")

    test_params = ["id=1", "user=1", "uid=1"]

    for param in test_params:
        url = f"{BASE_URL}/sqli?{param}"
        try:
            res = requests.get(url, headers=HEADERS, timeout=2)
            print(f"[測試] {url} -> {res.status_code}")
            if res.status_code == 200:
                found_urls.add((url, 200))
        except:
            pass


# ====== 報告輸出 ======
def save_report():
    with open("ctf_scan_report.txt", "w", encoding="utf-8") as f:
        f.write("=== CTF 掃描報告 ===\n\n")
        for url, status in found_urls:
            f.write(f"[{status}] {url}\n")

    print("\n📁 報告已儲存: ctf_scan_report.txt")


# ====== 主程式 ======
def main():
    print("🚀 CTF 掃描器啟動")
    print(f"目標: {BASE_URL}\n")

    # 1️⃣ 爬蟲
    scan_page(BASE_URL)

    # 2️⃣ 爆破
    dir_bruteforce()

    # 3️⃣ Header繞過
    header_bypass_test()

    # 4️⃣ SQLi入口
    param_scan()

    # 5️⃣ 存檔
    save_report()

    print("\n🎯 掃描完成！")


if __name__ == "__main__":
    main()