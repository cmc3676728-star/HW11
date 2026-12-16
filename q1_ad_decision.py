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

# 第一題原始資料
N = 100 + S
CPA_LIMIT = 80 + S
ads = [
    {"id": f"{student_id}-A", "impressions": 0,       "clicks": 0,     "spend": 0,                 "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100*N,   "clicks": 2*N,   "spend": CPA_LIMIT,         "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100*N,   "clicks": 2*N,   "spend": 2*CPA_LIMIT,       "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100*N,   "clicks": N*(1+S%2), "spend": CPA_LIMIT,                    "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100*N,   "clicks": 3*N,       "spend": 2*CPA_LIMIT + 2*(S%3-1),       "orders": 2},
]

# 測試一與測試二依序執行
for test_name, ctr_min in [("測試一", 0.02), ("測試二", 0.025)]:
    print("學號", student_id, test_name, "CTR門檻", ctr_min, "CPA門檻", CPA_LIMIT)
    for ad in ads:
        if ad["impressions"] == 0:
            ctr = None
            cpa = None
            decision = "尚無曝光"
        else:
            ctr = ad["clicks"] / ad["impressions"]
            cpa = ad["spend"] / ad["orders"] if ad["orders"] > 0 else None
            
            # 依優先順序判斷，使用短路的 and 避免除以零
            if ctr >= ctr_min and ad["orders"] > 0 and (ad["spend"] / ad["orders"] <= CPA_LIMIT):
                decision = "加碼"
            elif ctr >= ctr_min:
                decision = "改落地頁"
            else:
                decision = "換素材"
        print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)
    print("-" * 40)
