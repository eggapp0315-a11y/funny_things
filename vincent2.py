import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
import time

# =====================
# ⚙️ 基本設定（改這裡）
# =====================
BASE_URL = "http://127.0.0.1:5000"
DELAY = 0.3
OUTPUT_FILE = "掃描.txt"

# 常見隱藏目錄字典（CTF常用）
COMMON_PATHS = [
    "/admin",
    "/login",
    "/users",
    "/security",
    "/visit",
    "/xss",
    "/backup",
    "/secret",
    "/dashboard",
    "/api",
    "/.git",
    "/robots.txt"
]

visited = set()
found_urls = set()
forms_found = []

# =====================
# 🌐 判斷是否為內部網址
# =====================
def is_internal(url):
    base_domain = urlparse(BASE_URL).netloc
    target_domain = urlparse(url).netloc
    return base_domain == target_domain or target_domain == ""

# =====================
# 🔍 爬蟲：自動找所有頁面
# =====================
def crawl(url):
    if url in visited:
        return

    try:
        print(f"🔎 爬行中: {url}")
        visited.add(url)
        found_urls.add(url)

        response = requests.get(url, timeout=5)
        html = response.text

        # 記錄狀態碼
        print(f"   ↳ 狀態碼: {response.status_code}")

        soup = BeautifulSoup(html, "html.parser")

        # ===== 找所有連結 =====
        for tag in soup.find_all("a"):
            href = tag.get("href")
            if not href:
                continue

            full_url = urljoin(BASE_URL, href)

            if is_internal(full_url) and full_url not in visited:
                crawl(full_url)

        # ===== 找表單（登入/XSS）=====
        for form in soup.find_all("form"):
            action = form.get("action")
            method = form.get("method", "GET").upper()
            inputs = [inp.get("name") for inp in form.find_all("input")]

            form_info = {
                "page": url,
                "action": action,
                "method": method,
                "inputs": inputs
            }
            forms_found.append(form_info)
            print(f"🧪 發現表單: {action} | 方法: {method}")

        time.sleep(DELAY)

    except Exception as e:
        print(f"⚠ 無法訪問: {url} | 錯誤: {e}")

# =====================
# 🚨 目錄爆破（找隱藏頁）
# =====================
def directory_scan():
    print("\n🚨 開始目錄掃描（隱藏頁面）...")
    for path in COMMON_PATHS:
        full_url = urljoin(BASE_URL, path)
        try:
            res = requests.get(full_url, timeout=3)
            status = res.status_code

            if status in [200, 403]:
                print(f"🎯 發現可能頁面: {full_url} [{status}]")
                found_urls.add(full_url)

        except:
            pass

# =====================
# 📊 產生報告
# =====================
def generate_report():
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("==== 資安掃描報告 ====\n\n")

        f.write("🌐 發現的頁面：\n")
        for url in sorted(found_urls):
            f.write(url + "\n")

        f.write("\n🧪 發現的表單：\n")
        for form in forms_found:
            f.write(f"\n頁面: {form['page']}\n")
            f.write(f"Action: {form['action']}\n")
            f.write(f"Method: {form['method']}\n")
            f.write(f"Inputs: {form['inputs']}\n")

    print(f"\n📄 掃描報告已生成: {OUTPUT_FILE}")

# =====================
# 🚀 主程式
# =====================
if __name__ == "__main__":
    print("🛡️ 簡易資安掃描器啟動中...")
    print(f"🎯 目標: {BASE_URL}\n")

    # 1️⃣ 爬蟲掃描
    crawl(BASE_URL)

    # 2️⃣ 隱藏頁面掃描
    directory_scan()

    # 3️⃣ 生成報告
    generate_report()

    print("\n✅ 掃描完成！")