import matplotlib.pyplot as plt
import os

def create_charts(df, analyzer, output_dir="data/reports"):
    os.makedirs(output_dir, exist_ok=True)

    # 📈 Monthly Trend
    monthly = analyzer.monthly_trend()
    monthly.plot(kind='line', marker='o', title='Monthly Sales Trend')
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/monthly_trend.png")
    plt.close()

    # 🥧 Category Pie Chart
    category = analyzer.sales_by_category()
    category.plot(kind='pie', autopct='%1.1f%%', title='Sales by Category')
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/category_pie.png")
    plt.close()

    # 📊 Top Products Bar Chart
    top_products = analyzer.top_products()
    top_products.plot(kind='bar', title='Top Products')
    plt.ylabel("Sales")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/top_products.png")
    plt.close()

    print("📊 Charts saved in", output_dir)