import os
import zipfile
import requests

# ===== تنظیمات خودت =====
RENDER_API_KEY = "توکن_شخصی_Render_تو"
PROJECT_ID = "id_پروژه_Render_تو"  # numeric یا uuid
ZIP_FILE = "Minimalmath-One.zip"
STATIC_PATH = "static/"

# ===== مرحله ۱: استخراج فایل‌ها =====
with zipfile.ZipFile(ZIP_FILE, 'r') as zip_ref:
    zip_ref.extractall(STATIC_PATH)
print(f"فایل‌ها به {STATIC_PATH} استخراج شدند ✅")

# ===== مرحله ۲: آپلود و Deploy به Render =====
headers = {
    "Authorization": f"Bearer {RENDER_API_KEY}",
    "Content-Type": "application/json"
}

deploy_url = f"https://api.render.com/v1/services/{PROJECT_ID}/deploys"
response = requests.post(deploy_url, headers=headers, json={"clearCache": True})

if response.status_code == 201:
    print("Deploy شروع شد ✅")
else:
    print("خطا در Deploy:", response.text)
