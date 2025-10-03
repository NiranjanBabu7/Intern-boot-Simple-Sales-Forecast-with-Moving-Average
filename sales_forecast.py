import os
import pandas as pd
import matplotlib.pyplot as plt

# === File Paths ===
data_path = os.path.join("data", "train.csv")
plots_dir = "plots"
os.makedirs(plots_dir, exist_ok=True)

# === Load Data ===
try:
    df = pd.read_csv(data_path, parse_dates=["date"])
except FileNotFoundError:
    raise FileNotFoundError(f"Could not find {data_path}. Make sure train.csv is inside the 'data' folder.")

# === Data Preparation ===
# Group by date and sum sales across stores/items
df = df.groupby("date")["sales"].sum().reset_index()

# === Weekly & Monthly Moving Averages ===
df["weekly_ma"] = df["sales"].rolling(window=7).mean()
df["monthly_ma"] = df["sales"].rolling(window=30).mean()

# === Plotting Actual vs. Forecast (Trend Lines) ===
plt.figure(figsize=(14, 7))
plt.plot(df["date"], df["sales"], label="Actual Sales", alpha=0.7)
plt.plot(df["date"], df["weekly_ma"], label="7-Day Moving Average", linewidth=2)
plt.plot(df["date"], df["monthly_ma"], label="30-Day Moving Average", linewidth=2)

plt.title("Sales Forecast with Moving Averages", fontsize=16)
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)

plot_path = os.path.join(plots_dir, "moving_average_forecast.png")
plt.savefig(plot_path, dpi=300)
plt.show()

print(f"✅ Forecast plot saved to {plot_path}")
