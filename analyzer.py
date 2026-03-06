import pandas as pd

class SalesAnalyzer:

    def __init__(self, df):
        self.df = df

    def basic_stats(self):
        stats = {
            "Total Sales": self.df['total_amount'].sum(),
            "Total Orders": len(self.df),
            "Average Order Value": self.df['total_amount'].mean(),
            "Unique Customers": self.df['customer_id'].nunique(),
            "Unique Products": self.df['product_id'].nunique()
        }
        return stats

    def sales_by_category(self):
        return (
            self.df.groupby('category')['total_amount']
            .sum()
            .sort_values(ascending=False)
        )

    def monthly_trend(self):
        self.df['month'] = self.df['order_date'].dt.to_period('M')
        return self.df.groupby('month')['total_amount'].sum()

    def top_products(self, n=5):
        return (
            self.df.groupby('product_id')['total_amount']
            .sum()
            .sort_values(ascending=False)
            .head(n)
        )