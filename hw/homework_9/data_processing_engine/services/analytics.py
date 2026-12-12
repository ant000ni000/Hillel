import os
class SalesAnalytics:

    def __init__(self):
        self.total_sales = 0
        self.completed_sales = 0
        self.total_revenue = 0.0

        self.product_quantities = {}
        self.category_revenue = {}
        self.product_revenue = {}

    def add_sale(self, sale):
        self.total_sales += 1
        if sale.status != "completed":
            return
        self.completed_sales += 1


        revenue = sale.get_revenue()
        self.total_revenue += revenue
        #оказивается що в dict.get можно поставити значення за замовчуванням, тому скористовуюсь цим, таким чином трошки зріжу код тому що не буду перевіряти данні зайвий раз
        self.product_quantities[sale.product] = (self.product_quantities.get(sale.product, 0)+ sale.quantity)
        self.category_revenue[sale.category] = (self.category_revenue.get(sale.category, 0) + revenue)
        self.product_revenue[sale.product] = (self.product_revenue.get(sale.product, 0) + revenue)

    def generate_report(self):
        if self.completed_sales > 0:
            average_check = self.total_revenue / self.completed_sales
        else:
            average_check = 0

        if self.product_quantities:
            popular_product = max(self.product_quantities, key=self.product_quantities.get)
        else:
            popular_product = "N/A"

        if self.category_revenue:
            highest_category = max(
                self.category_revenue,
                key=self.category_revenue.get
            )
        else:
            highest_category = "N/A"

        top_products = sorted(self.product_revenue.items(),key=lambda item: item[1],reverse=True )[:5] #соритрую словник за значеннями та срізаю його, таким чином отримаю топ 5
        lines = [
            "========== SALES ANALYTICS ==========",
            f"Total sales: {self.total_sales}",
            f"Completed sales: {self.completed_sales}",
            f"Total revenue: {self.total_revenue:.2f}",
            f"Average check: {average_check:.2f}",
            "",
            f"Most popular product: {popular_product}",
            f"Highest revenue category: {highest_category}",
            "",
            "Top 5 products:"
        ]

        for index, (product, revenue) in enumerate(top_products, start=1):
            lines.append(f"{index}. {product} - {revenue:.2f}")

        lines.append("=====================================")

        return "\n".join(lines)

    def save_report(self, file_path="reports/sales_report.txt"):

        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        report = self.generate_report()

        with open(file_path, "w", encoding="utf-8") as file:
            file.write(report)