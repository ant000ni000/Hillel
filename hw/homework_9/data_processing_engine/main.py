from generators.sales_generator import read_sales
from models.sale import Sale
from services.analytics import SalesAnalytics

def main():
    analytics = SalesAnalytics()
    invalid_sales = 0

    for chunk in read_sales():
        for row in chunk:
            try:
                sale = Sale(row)
                analytics.add_sale(sale)
            except ValueError as error:
                invalid_sales += 1
                print(f"Invalid sale: {error}")

    analytics.save_report()

    print("\nSales processing completed.")
    print(f"Total attempts: {Sale.total_attempts}")
    print(f"Successful creations: {Sale.successful_creations}")
    print(f"Invalid sales: {invalid_sales}")
    print("Report saved to reports/sales_report.txt")


if __name__ == "__main__":
    main()
