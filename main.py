
from data import daily_sales
from dashboard import Dashboard

# إنشاء اللوحة
dashboard = Dashboard(daily_sales)

print("=" * 50)
print("  BARNS'S COFFEE SALES DASHBOARD")
print("=" * 50)

# 1. أعلى فرع
top = dashboard.top_branch()
print(f"\n1. أعلى فرع في الطلبات:")
print(f"   → {top['top_orders'][0]} ({top['top_orders'][1]} طلب)")
print(f"\n   أعلى فرع في الإيرادات:")
print(f"   → {top['top_revenue'][0]} (${top['top_revenue'][1]})")

# 2. الفروع التي تحتاج مراجعة
need = dashboard.need_review()
print(f"\n2. الفروع التي تحتاج مراجعة:")
if need:
    for branch in need:
        print(f"   → {branch}")
else:
    print("   → لا توجد فروع تحتاج مراجعة")

# 3. أفضل يوم
day, revenue = dashboard.best_day()
print(f"\n3. اليوم الأعلى إيرادات:")
print(f"   → {day} (${revenue})")

# 4. متوسط التقييم
ratings = dashboard.avg_rating()
print(f"\n4. متوسط التقييم لكل فرع:")
for branch, rating in ratings.items():
    print(f"   → {branch}: {rating:.2f}/5.0")

# 5. الإيرادات لكل طلب
rpo = dashboard.revenue_per_order()
print(f"\n5. الإيرادات لكل طلب:")
print(f"   → ${rpo} لكل طلب")

print("\n" + "=" * 50)
print("  التقرير النهائي - حفظ في ملف")
print("=" * 50)

# حفظ التقرير في ملف
with open("dashboard_report.txt", "w", encoding="utf-8") as file:
    file.write("BARNS'S COFFEE DASHBOARD REPORT\n")
    file.write("=" * 40 + "\n\n")
    
    file.write(f"1. أعلى فرع في الطلبات: {top['top_orders'][0]} ({top['top_orders'][1]} طلب)\n")
    file.write(f"   أعلى فرع في الإيرادات: {top['top_revenue'][0]} (${top['top_revenue'][1]})\n\n")
    
    file.write(f"2. الفروع التي تحتاج مراجعة: {', '.join(need) if need else 'لا توجد'}\n\n")
    
    file.write(f"3. اليوم الأعلى إيرادات: {day} (${revenue})\n\n")
    
    file.write(f"4. متوسط التقييم لكل فرع:\n")
    for branch, rating in ratings.items():
        file.write(f"   {branch}: {rating:.2f}\n")
    
    file.write(f"\n5. الإيرادات لكل طلب: ${rpo}\n")

print(" تم حفظ التقرير في ملف: dashboard_report.txt")