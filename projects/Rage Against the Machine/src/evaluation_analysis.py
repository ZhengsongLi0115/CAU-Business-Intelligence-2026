
import pandas as pd
from pathlib import Path

# Output directory
output = Path(__file__).resolve().parent

# Experimental results
data = [
    ["1-1", "Tokyo", 100, "Lowest Price", 0, 133, 50.67, 7.23],
    ["1-2", "Tokyo", 100, "Highest Rating", 0, 133, 76.33, 8.97],
    ["2-1", "Tokyo", 140, "Lowest Price", 0, 315, 50.67, 7.23],
    ["2-2", "Tokyo", 140, "Highest Rating", 0, 315, 114.00, 9.37],
    ["3-1", "Seoul", 50, "Lowest Price", 0, 162, 16.00, 5.70],
    ["3-2", "Seoul", 50, "Highest Rating", 0, 162, 43.00, 9.87],
    ["4-1", "Seoul", 70, "Lowest Price", 0, 300, 16.00, 5.70],
    ["4-2", "Seoul", 70, "Highest Rating", 0, 300, 50.33, 10.00],
    ["5", "Seoul", 70, "Highest Rating", 20, 238, 61.33, 9.53]
]

columns = [
    "Test_ID",
    "Destination",
    "Budget_USD",
    "Strategy",
    "Minimum_Reviews",
    "Eligible_Hotels",
    "Average_Price_USD",
    "Average_Rating"
]

df = pd.DataFrame(data, columns=columns)

# Individual prices verified from screenshots
prices = [
    [47, 52, 53],
    [66, 79, 84],
    [47, 52, 53],
    [137, 66, 139],
    [15, 16, 17],
    [32, 48, 49],
    [15, 16, 17],
    [32, 62, 57],
    [48, 69, 67]
]

# Budget compliance evaluation
df["Recommendations"] = [len(p) for p in prices]

df["Within_Budget"] = [
    sum(price <= budget for price in group)
    for group, budget in zip(prices, df["Budget_USD"])
]

df["Budget_Compliance_Percent"] = (
    df["Within_Budget"] / df["Recommendations"] * 100
)

# Save experimental results
df.to_csv(
    output / "evaluation_results.csv",
    index=False,
    encoding="utf-8-sig",
    float_format="%.2f"
)

# Overall evaluation
total = df["Recommendations"].sum()
compliant = df["Within_Budget"].sum()
compliance = compliant / total * 100

# Compare ranking strategies
baseline = df[df["Minimum_Reviews"] == 0]

comparison = baseline.pivot(
    index=["Destination", "Budget_USD"],
    columns="Strategy",
    values=["Average_Price_USD", "Average_Rating"]
)

# Minimum reviews analysis
before = df[df["Test_ID"] == "4-2"].iloc[0]
after = df[df["Test_ID"] == "5"].iloc[0]

reduction = (
    (before["Eligible_Hotels"] - after["Eligible_Hotels"])
    / before["Eligible_Hotels"] * 100
)

print("=" * 60)
print("HOTEL RECOMMENDATION - PERFORMANCE EVALUATION")
print("=" * 60)

print(df.to_string(index=False))

print("\nOVERALL RESULTS")
print(f"Total tests: {len(df)}")
print(f"Total recommendations: {total}")
print(f"Within budget: {compliant}")
print(f"Budget compliance: {compliance:.2f}%")

print("\nRANKING COMPARISON")
print(comparison.to_string())

print("\nMINIMUM REVIEWS ANALYSIS")
print(f"Hotels before filtering: {before['Eligible_Hotels']}")
print(f"Hotels after filtering: {after['Eligible_Hotels']}")
print(f"Candidate reduction: {reduction:.2f}%")

print(
    f"Average price change: "
    f"${after['Average_Price_USD'] - before['Average_Price_USD']:.2f}"
)

print(
    f"Average rating change: "
    f"{after['Average_Rating'] - before['Average_Rating']:.2f}"
)

print("\nCSV file generated successfully.")
print(output / "evaluation_results.csv")
