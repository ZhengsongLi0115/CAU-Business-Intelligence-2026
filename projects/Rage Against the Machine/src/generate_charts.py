
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
output = Path(__file__).resolve().parent

# Load experimental results
df = pd.read_csv(output / "evaluation_results.csv")

# Select baseline experiments
baseline = df[df["Minimum_Reviews"] == 0].copy()

baseline["Scenario"] = (
    baseline["Destination"]
    + " $"
    + baseline["Budget_USD"].astype(str)
)

scenarios = [
    "Tokyo $100",
    "Tokyo $140",
    "Seoul $50",
    "Seoul $70"
]

strategies = ["Lowest Price", "Highest Rating"]

# Chart 1: Average price comparison
price = baseline.pivot(
    index="Scenario",
    columns="Strategy",
    values="Average_Price_USD"
).reindex(index=scenarios, columns=strategies)

ax = price.plot(kind="bar", figsize=(10, 6))

ax.set_title("Average Hotel Price Comparison")
ax.set_xlabel("Experimental Scenario")
ax.set_ylabel("Average Price (USD)")
ax.set_ylim(0, 135)
ax.legend(title="Ranking Strategy")
ax.tick_params(axis="x", rotation=0)

for bars in ax.containers:
    ax.bar_label(bars, fmt="$%.2f", padding=3)

plt.tight_layout()
plt.savefig(output / "average_price.png", dpi=300)
plt.close()

# Chart 2: Average rating comparison
rating = baseline.pivot(
    index="Scenario",
    columns="Strategy",
    values="Average_Rating"
).reindex(index=scenarios, columns=strategies)

ax = rating.plot(kind="bar", figsize=(10, 6))

ax.set_title("Average Guest Rating Comparison")
ax.set_xlabel("Experimental Scenario")
ax.set_ylabel("Average Guest Rating")
ax.set_ylim(0, 11)
ax.legend(title="Ranking Strategy")
ax.tick_params(axis="x", rotation=0)

for bars in ax.containers:
    ax.bar_label(bars, fmt="%.2f", padding=3)

plt.tight_layout()
plt.savefig(output / "average_rating.png", dpi=300)
plt.close()

# Chart 3: Minimum reviews analysis
before = df[df["Test_ID"] == "4-2"].iloc[0]
after = df[df["Test_ID"] == "5"].iloc[0]

metrics = [
    ("Eligible_Hotels", "Eligible Hotels", "%.0f"),
    ("Average_Price_USD", "Average Price (USD)", "$%.2f"),
    ("Average_Rating", "Average Guest Rating", "%.2f")
]

fig, axes = plt.subplots(1, 3, figsize=(13, 5))

for ax, (column, title, fmt) in zip(axes, metrics):
    values = [before[column], after[column]]

    bars = ax.bar(
        ["Any", "20+"],
        values
    )

    ax.set_title(title)
    ax.set_xlabel("Minimum Reviews")
    ax.set_ylim(0, max(values) * 1.2)
    ax.bar_label(bars, fmt=fmt, padding=4)

fig.suptitle(
    "Impact of Minimum Review Count: Seoul $70",
    fontsize=15
)

plt.tight_layout()
plt.savefig(output / "minimum_reviews.png", dpi=300)
plt.close()

print("=" * 50)
print("DATA VISUALIZATION COMPLETED")
print("=" * 50)
print("1. average_price.png")
print("2. average_rating.png")
print("3. minimum_reviews.png")
print("\nAll charts generated successfully.")
print(f"Output directory: {output}")
