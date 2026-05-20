# dashboard.py
# لوحة المعلومات المبسطة

from data import daily_sales, target_revenue

class Dashboard:
    def __init__(self, sales):
        self.sales = sales
    
    # سؤال 1: أعلى فرع في الطلبات والإيرادات
    def top_branch(self):
        orders_sum = {}
        revenue_sum = {}
        
        for sale in self.sales:
            branch = sale["branch"]
            orders_sum[branch] = orders_sum.get(branch, 0) + sale["orders"]
            revenue_sum[branch] = revenue_sum.get(branch, 0) + sale["revenue"]
        
        top_orders = max(orders_sum, key=orders_sum.get)
        top_revenue = max(revenue_sum, key=revenue_sum.get)
        
        return {
            "top_orders": (top_orders, orders_sum[top_orders]),
            "top_revenue": (top_revenue, revenue_sum[top_revenue])
        }
    
    # سؤال 2: الفروع التي تحتاج مراجعة
    def need_review(self):
        # حساب متوسط التقييم لكل فرع
        rating_sum = {}
        rating_count = {}
        
        for sale in self.sales:
            branch = sale["branch"]
            rating_sum[branch] = rating_sum.get(branch, 0) + sale["rating"]
            rating_count[branch] = rating_count.get(branch, 0) + 1
        
        review_list = []
        
        for branch in rating_sum:
            avg_rating = rating_sum[branch] / rating_count[branch]
            
            # الشرط: تقييم أقل من 4.0
            if avg_rating < 4.0:
                review_list.append(branch)
            
            # الشرط: إيرادات أقل من الهدف
            total_revenue = sum(s["revenue"] for s in self.sales if s["branch"] == branch)
            if total_revenue < target_revenue[branch]:
                if branch not in review_list:
                    review_list.append(branch)
        
        return review_list
    
    # سؤال 3: اليوم الأعلى إيرادات
    def best_day(self):
        day_revenue = {}
        
        for sale in self.sales:
            date = sale["date"]
            day_revenue[date] = day_revenue.get(date, 0) + sale["revenue"]
        
        best = max(day_revenue, key=day_revenue.get)
        return (best, day_revenue[best])
    
    # سؤال 4: متوسط التقييم لكل فرع
    def avg_rating(self):
        rating_sum = {}
        rating_count = {}
        
        for sale in self.sales:
            branch = sale["branch"]
            rating_sum[branch] = rating_sum.get(branch, 0) + sale["rating"]
            rating_count[branch] = rating_count.get(branch, 0) + 1
        
        result = {}
        for branch in rating_sum:
            result[branch] = rating_sum[branch] / rating_count[branch]
        
        return result
    
    # سؤال 5: الإيرادات لكل طلب
    def revenue_per_order(self):
        total_revenue = sum(s["revenue"] for s in self.sales)
        total_orders = sum(s["orders"] for s in self.sales)
        
        return round(total_revenue / total_orders, 2)