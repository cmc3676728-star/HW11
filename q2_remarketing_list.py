# 作業編號：HW11
# 姓名：日月
# 學號：請於執行時輸入

# 共用設定
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)
print("-" * 40)

# 第二題原始資料
BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]

# 測試一與測試二依序執行
for test_name, max_sends in [("測試一", 3), ("測試二", 4)]:
    print("學號", student_id, test_name, "預算", BUDGET, "人數上限", max_sends)
    
    # 每次測試皆重設狀態
    remaining = BUDGET
    sent_ids = []
    i = 0
    checked = 0
    
    while i < len(candidates):
        if len(sent_ids) >= max_sends:
            break
            
        person = candidates[i]
        i += 1          # 提前更新索引，確保 continue 時不會陷入無窮迴圈
        checked += 1
        
        if person["id"] in sent_ids:
            status = "重複"
            print(person["id"], status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
            continue
            
        if person["unsubscribed"]:
            status = "已退訂"
            print(person["id"], status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
            continue
            
        if person["cost"] > remaining:
            status = "預算不足"
            print(person["id"], status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
            continue
            
        # 成功發送
        remaining -= person["cost"]
        sent_ids.append(person["id"])
        status = "已發送"
        print(person["id"], status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        
    total_spent = BUDGET - remaining
    unchecked = len(candidates) - checked
    print("成功 ID 清單:", sent_ids)
    print("總花費:", total_spent, "剩餘預算:", remaining, "實際檢查筆數:", checked, "未檢查筆數:", unchecked)
    print("-" * 40)
