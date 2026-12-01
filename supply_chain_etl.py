import pandas as pd

df = pd.read_csv("delivery_logs.csv")
df["order_time"] = pd.to_datetime(df["order_time"], errors="coerce")
df["delivered_time"] = pd.to_datetime(df["delivered_time"], errors="coerce")
df.dropna(subset=["order_time", "delivered_time"], inplace=True)

df["delivery_duration_mins"] = (df["delivered_time"] - df["order_time"]).dt.total_seconds() / 60.0
df["sla_breach"] = (df["delivery_duration_mins"] > 45).astype(int)

df.to_csv("cleaned_delivery_logs.csv", index=False)
print("Supply chain ETL completed.")
