import time
import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# ⭐ 建立 Flask
app = Flask(__name__)

# ⭐ 設定資料庫完整路徑（最重要）
BASE_DIR = r"C:\Users\eggap\Desktop\security-lab\instance"
DB_PATH = os.path.join(BASE_DIR, "security_lab.db")

app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# ⭐ 必須和主程式模型完全一樣
class BlockedIP(db.Model):
    __tablename__ = "blocked_ip"   # ⭐ 強制指定表名（關鍵）
    id = db.Column(db.Integer, primary_key=True)
    ip = db.Column(db.String(50), unique=True)
    block_time = db.Column(db.Integer)

UNBLOCK_SECONDS = 10

print("🛡 資料庫自動解封服務啟動中...")
print("📂 使用資料庫位置:", DB_PATH)

with app.app_context():
    while True:
        now = int(time.time())
        blocked_list = BlockedIP.query.all()

        if blocked_list:
            print(f"目前封鎖IP數量: {len(blocked_list)}")

        for entry in blocked_list:
            duration = now - entry.block_time
            print(f"IP {entry.ip} 已封鎖 {duration} 秒")

            if duration >= UNBLOCK_SECONDS:
                print(f"🔓 已自動解封 IP: {entry.ip}")
                db.session.delete(entry)

        db.session.commit()
        time.sleep(1)