import json
import os

DB_PATH = "data/karvands.json"
REPORT_PATH = "data/report.json"

def initialize_db():
    if not os.path.exists("data"):
        os.makedirs("data")
    if not os.path.exists(DB_PATH):
        save_data({"bootcamp": {"title": "Karvand Python", "year": 2026}, "karvands": []})

def load_data():
    try:
        with open(DB_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        initialize_db()
        return {"bootcamp": {"title": "Karvand Python", "year": 2026}, "karvands": []}

def save_data(data):
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def input_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("ارور : لطفا یک عدد صحیح وارد کنید.")

def input_score(prompt):
    while True:
        score = input_int(prompt)
        if 0 <= score <= 100:
            return score
        print("ازرور: امتیاز باید بین ۰ تا ۱۰۰ باشد.")

def add_karvand():
    data = load_data()
    next_id = max([k['id'] for k in data['karvands']], default=0) + 1
    
    print(f"\n--- افزودن کاروند جدید (ID: {next_id}) ---")
    full_name = input("نام و نام خانوادگی: ")
    email = input("ایمیل: ")
    city = input("شهر: ")
    degree = input("مقطع تحصیلی: ")
    field = input("رشته تحصیلی: ")
    
    skills = []
    while True:
        s_name = input("نام مهارت (یا 'done' برای اتمام): ")
        if s_name.lower() == 'done': break
        s_level = input("سطح مهارت (Beginner/Senior/...): ")
        s_score = input_score("امتیاز مهارت (0-100): ")
        skills.append({"name": s_name, "level": s_level, "score": s_score})

    new_karvand = {
        "id": next_id,
        "full_name": full_name,
        "email": email,
        "city": city,
        "education": {"degree": degree, "field": field},
        "skills": skills
    }
    
    data['karvands'].append(new_karvand)
    save_data(data)
    print("کاروند با موفقیت ذخیره شد.")

def display_all():
    data = load_data()
    if not data['karvands']:
        print("\n لیست خالیه")
        return
    for k in data['karvands']:
        print(f"ID: {k['id']} | Name: {k['full_name']} | City: {k['city']} | Skills: {len(k['skills'])}")

def search_karvand():
    data = load_data()
    print("\n1. جست‌وجو با ID\n2. جست‌وجو بر اساس مهارت")
    choice = input("انتخاب: ")
    
    if choice == '1':
        target_id = input_int("ID مورد نظر: ")
        result = next((k for k in data['karvands'] if k['id'] == target_id), None)
        print(json.dumps(result, indent=4, ensure_ascii=False) if result else " یافت نشد.")
    elif choice == '2':
        skill_name = input("نام مهارت: ").lower()
        results = [k['full_name'] for k in data['karvands'] for s in k['skills'] if skill_name in s['name'].lower()]
        print(f"افراد دارای این مهارت: {results}" if results else "موردی یافت نشد.")

def edit_karvand():
    data = load_data()
    target_id = input_int("ID کاروند برای ویرایش: ")
    for k in data['karvands']:
        if k['id'] == target_id:
            print("مقادیر جدید را وارد کنید (خالی بگذارید تا تغییر نکند):")
            k['email'] = input(f"ایمیل جدید ({k['email']}): ") or k['email']
            k['city'] = input(f"شهر جدید ({k['city']}): ") or k['city']
            save_data(data)
            print("ویرایش انجام شد.")
            return
    print("کاروند یافت نشد.")

def delete_karvand():
    data = load_data()
    target_id = input_int("ID کاروند برای حذف: ")
    initial_count = len(data['karvands'])
    data['karvands'] = [k for k in data['karvands'] if k['id'] != target_id]
    if len(data['karvands']) < initial_count:
        save_data(data)
        print(" حذف شد.")
    else:
        print(" یافت نشد.")

def generate_report():
    data = load_data()
    ks = data['karvands']
    if not ks: return print("داده‌ای برای گزارش وجود ندارد.")
    
    all_scores = [s['score'] for k in ks for s in k['skills']]
    report = {
        "total_karvands": len(ks),
        "total_skills_recorded": len(all_scores),
        "average_score": sum(all_scores) / len(all_scores) if all_scores else 0,
        "cities": list(set(k['city'] for k in ks)),
        "unique_skills": list(set(s['name'] for k in ks for s in k['skills']))
    }
    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4, ensure_ascii=False)
    print(f" گزارش در {REPORT_PATH} ذخیره شد.")

def main():
    initialize_db()
    while True:
        print("\nKarvand Manager")
        print("1. افزودن | 2. نمایش همه | 3. جست‌وجو | 5. ویرایش | 6. حذف | 7. گزارش | 8. خروج")
        choice = input("انتخاب کنید: ")
        if choice == '1': add_karvand()
        elif choice == '2': display_all()
        elif choice == '3': search_karvand()
        elif choice == '5': edit_karvand()
        elif choice == '6': delete_karvand()
        elif choice == '7': generate_report()
        elif choice == '8': break
        else: print(" گزینه نامعتبر.")

if __name__ == "__main__":
    main()


""" اگع الان خوندن کد تموم کردید احتمالا متوجه این شدید که 
بخش هایی از کد شاید بهتر نوشته شدن و بخش هایی بدتر خب دلیلش اینکه من کرات از جی پی تی استفاده کردم
جون تمرین واقعا نسبت به تمرین قبلی خیلی سخت تر بود. تنها قسمت سادش بخش گیت بوده
"""