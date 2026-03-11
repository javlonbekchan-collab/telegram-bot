import json

def load_data():
    with open('database.json', 'r', encoding='utf-8') as f:
        return json.load(f)

def suggest_university(user_ball, user_subjects):
    data = load_data()
    results = []
    
    for uni in data['universities']:
        for direction in uni['directions']:
            # Fanlar mos kelishini tekshirish
            if set(user_subjects) == set(direction['subjects']):
                # Kirish ehtimolini hisoblash (Simple AI logic)
                if user_ball >= direction['grant']:
                    chance = "Juda yuqori (Grant ehtimoli)"
                elif user_ball >= direction['contract']:
                    chance = "Yuqori (Kontrakt ehtimoli)"
                elif user_ball >= direction['contract'] - 20:
                    chance = "O'rtacha (Super-kontrakt bo'lishi mumkin)"
                else:
                    chance = "Past"
                
                results.append({
                    "university": uni['name'],
                    "direction": direction['name'],
                    "chance": chance
                })
    return results

# Test qilish uchun:
if __name__ == "__main__":
    my_ball = float(input("Ballingizni kiriting: "))
    # Hozircha fanlarni qo'lda kiritamiz (keyinchalik NLP buni o'zi qiladi)
    subjects = ["Matematika", "Fizika"]
    
    predictions = suggest_university(my_ball, subjects)
    print("\n--- Natijalar ---")
    for p in predictions:
        print(f"OTM: {p['university']} | Yo'nalish: {p['direction']} | Imkoniyat: {p['chance']}")


import json

def calculate_chance(user_ball, target_ball):
    # Ballar orasidagi farqqa qarab ehtimollikni foizda hisoblash
    diff = user_ball - target_ball
    if diff >= 0: return 95  # Ball yetarli bo'lsa, ehtimollik juda yuqori
    if diff >= -10: return 70 # Ball biroz kam bo'lsa (60-80% oralig'ida) 
    if diff >= -20: return 40 # Pastroq ehtimollik
    return 10

def suggest_advanced(user_ball, user_subjects):
    with open('database.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    results = []
    for uni in data['universities']:
        for d in uni['directions']:
            if set(user_subjects) == set(d['subjects']):
                # Grant va Kontrakt uchun alohida ehtimollik
                grant_chance = calculate_chance(user_ball, d['grant'])
                contract_chance = calculate_chance(user_ball, d['contract'])
                
                results.append({
                    "uni": uni['name'],
                    "dir": d['name'],
                    "region": uni['region'],
                    "mode": d['mode'],
                    "g_chance": grant_chance,
                    "c_chance": contract_chance
                })
    return sorted(results, key=lambda x: x['c_chance'], reverse=True)