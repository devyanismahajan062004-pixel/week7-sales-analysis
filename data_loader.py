import pandas as pd

def load_sales_data(path):
    try:
        df = pd.read_csv(path)

        if 'order_date' in df.columns:
            df['order_date'] = pd.to_datetime(df['order_date'])

        print("✅ Data loaded successfully")
        print(df.info())
        return df

    except Exception as e:
        print("❌ Error loading file:", e)
        return None