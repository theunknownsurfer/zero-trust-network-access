import sqlite3
import os
import sys

# 🔐 Define your device and IP (only these can update the DB)
MY_DEVICE = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 OPR/119.0.0.0"
MY_IP = "127.0.0.1"
DB_PATH = "database/ztna.db"

def update_user_auth(username, device, ip):
    if device != MY_DEVICE or ip != MY_IP:
        print("❌ Access Denied: Unauthorized device or IP.")
        return

    if not os.path.exists(DB_PATH):
        print(f"❌ Database not found at {DB_PATH}")
        return

    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE users
            SET authorized_devices = ?, allowed_ips = ?
            WHERE username = ?
        """, (device, ip, username))

        conn.commit()
        conn.close()

        print(f"✅ Access granted. Device/IP updated for user: {username}")
    except Exception as e:
        print(f"❌ Failed to update: {e}")

# 🧪 Example usage
if __name__ == "__main__":
    username = input("Enter username: ")
    device = input("Enter your device User-Agent: ")
    ip = input("Enter your IP address: ")

    update_user_auth(username, device, ip)