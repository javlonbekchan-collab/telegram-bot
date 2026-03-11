import requests
from bs4 import BeautifulSoup
import json
import time

def check_updates():
    with open('database.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print("🌐 Universitet saytlari tekshirilmoqda...")
    
    for uni in data['universities']:
        try:
            # Saytga kirish
            response = requests.get(uni['url'], timeout=5)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Saytdagi barcha matnlarni olish
            page_text = soup.get_text().lower()
            
            # Kalit so'zlarni qidirish
            keywords = ["ball", "kvota", "qabul", "2026", "admission"]
            found = [word for word in keywords if word in page_text]
            
            if found:
                print(f"✅ {uni['name']}: Yangi ma'lumot topildi! ({', '.join(found)})")
            else:
                print(f"⏳ {uni['name']}: O'zgarish yo'q.")
                
        except Exception as e:
            print(f"❌ {uni['name']}: Saytga ulanib bo'lmadi.")
        
        time.sleep(1) # Saytlarni "charchatib" qo'ymaslik uchun

if __name__ == "__main__":
    check_updates()