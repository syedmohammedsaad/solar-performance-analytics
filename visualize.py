import pandas as pd
import matplotlib.pyplot as plt

# Read the processed data
df = pd.read_csv("processed_data.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Sort by date
df = df.sort_values("Date")

# Get date range from user
start = input(f"Start date (YYYY-MM-DD) [default: {df['Date'].min().date()}]: ").strip()
end = input(f"End date (YYYY-MM-DD) [default: {df['Date'].max().date()}]: ").strip()

# Convert input to datetime with validation
try:
    start_date = pd.to_datetime(start) if start else df["Date"].min()
    end_date = pd.to_datetime(end) if end else df["Date"].max()
except ValueError:
    print("Error: Invalid date format. Please enter dates in YYYY-MM-DD format.")
    exit()

# Check date order
if start_date > end_date:
    print("Error: Start date must not be after the end date.")
    exit()

# Filter the DataFrame
df = df[(df["Date"] >= start_date) & (df["Date"] <= end_date)].copy()

# Check if any data remains
if df.empty:
    print("No data available for the selected date range.")
    exit()

# 30 day moving average
df["MovingAVG"] = df["PR"].rolling(window = 30).mean()

# Dynamic Target Budget PR
base_budget = 73.9
base_date = pd.Timestamp("2019-07-01")

budget = []

for date in df["Date"]:

    # Calculate completed budget years since July 1, 2019
    years = date.year - base_date.year

    # If the current date is before July 1, don't count the current year
    if (date.month, date.day) < (7, 1):
        years -= 1

    # Prevent negative values for dates before the base date
    years = max(0, years)

    target = base_budget * ((1 - 0.008) ** years)
    budget.append(target)

df["TargetBudget"] = budget

# Average PR values
avg_7 = df["PR"].tail(7).mean()
avg_30 = df["PR"].tail(30).mean()
avg_60 = df["PR"].tail(60).mean()
avg_90 = df["PR"].tail(90).mean()
avg_365 = df["PR"].tail(365).mean()
avg_lifetime = df["PR"].mean()

# Count PR points above Target Budget
points_above = (df["PR"] > df["TargetBudget"]).sum()

# Percentage of points above Target Budget
percentage = (points_above / len(df)) * 100

print("Points Above Target Budget:", points_above)
print("Percentage:", round(percentage, 1), "%")

# Assign colors based on GHI
colors = []

for value in df["GHI"]:
    if value < 2:
        colors.append("navy")
    elif value < 4:
        colors.append("deepskyblue")
    elif value < 6:
        colors.append("orange")
    else:
        colors.append("brown")

# Create figure
plt.figure(figsize=(15, 6))

# Scatter plot
plt.scatter(
    df["Date"],
    df["PR"],
    c=colors,
    alpha=0.7,
    s=15
)

# line plot (Moving avg line)
plt.plot (
    df["Date"], 
    df["MovingAVG"],
    color = "red",
    linewidth = 2,
    label = "30-day moving average")

# Budget line
plt.plot(
    df["Date"],
    df["TargetBudget"],
    color="darkgreen",
    linewidth=2,
    label="Target Budget PR"
)
# Labels
plt.title("Performance Ratio Evolution")
plt.xlabel("Date")
plt.ylabel("Performance Ratio (%)")

# Grid
plt.grid(True)
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.text(
    0.45, 0.32,
    f"Points above Target Budget PR = {points_above}/{len(df)} = {percentage:.1f}%",
    transform=plt.gca().transAxes,
    fontsize=9,
    color="black"
)
plt.text(
    0.97, 0.06,
    f"Average PR last 7d : {avg_7:.1f}%\n"
    f"Average PR last 30d: {avg_30:.1f}%\n"
    f"Average PR last 60d: {avg_60:.1f}%\n"
    f"Average PR last 90d: {avg_90:.1f}%\n"
    f"Average PR last 365d: {avg_365:.1f}%\n"
    f"Average PR Lifetime: {avg_lifetime:.1f}%",
    transform=plt.gca().transAxes,
    fontsize=9,
    fontfamily="monospace",
    verticalalignment="bottom",
    horizontalalignment="right",
    bbox=dict(facecolor="white", edgecolor="gray", boxstyle="round,pad=0.5", alpha=0.9)
)
plt.show()


