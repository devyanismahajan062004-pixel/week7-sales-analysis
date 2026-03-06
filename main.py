from sales_analyzer.data_loader import load_sales_data
from sales_analyzer.data_cleaner import clean_data
from sales_analyzer.analyzer import SalesAnalyzer
from sales_analyzer.visualizer import create_charts
from sales_analyzer.reporter import export_report

DATA_PATH = "data/raw/sales_data.csv"

def menu():
    print("\n📊 SALES ANALYSIS DASHBOARD")
    print("1. Load & Clean Data")
    print("2. Show Basic Statistics")
    print("3. Show Sales by Category")
    print("4. Show Monthly Trend")
    print("5. Generate Charts")
    print("6. Export Excel Report")
    print("7. Exit")

def main():
    df = None
    analyzer = None

    while True:
        menu()
        choice = input("Enter choice: ")

        if choice == "1":
            df = load_sales_data(DATA_PATH)
            df = clean_data(df)
            analyzer = SalesAnalyzer(df)

        elif choice == "2" and analyzer:
            print(analyzer.basic_stats())

        elif choice == "3" and analyzer:
            print(analyzer.sales_by_category())

        elif choice == "4" and analyzer:
            print(analyzer.monthly_trend())

        elif choice == "5" and analyzer:
            create_charts(df, analyzer)

        elif choice == "6" and analyzer:
            export_report(df, analyzer)

        elif choice == "7":
            print("👋 Exiting...")
            break

        else:
            print("⚠️ Please load data first!")

if __name__ == "__main__":
    main()