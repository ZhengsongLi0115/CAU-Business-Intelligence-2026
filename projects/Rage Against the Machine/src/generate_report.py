
import pandas as pd
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Project directory
output = Path(__file__).resolve().parent

# Load experimental data
df = pd.read_csv(output / "evaluation_results.csv")

# Calculate evaluation metrics
total_tests = len(df)
total_results = df["Recommendations"].sum()
within_budget = df["Within_Budget"].sum()
compliance = within_budget / total_results * 100

before = df[df["Test_ID"] == "4-2"].iloc[0]
after = df[df["Test_ID"] == "5"].iloc[0]

reduction = (
    (before["Eligible_Hotels"] - after["Eligible_Hotels"])
    / before["Eligible_Hotels"] * 100
)

price_change = (
    after["Average_Price_USD"]
    - before["Average_Price_USD"]
)

rating_change = (
    after["Average_Rating"]
    - before["Average_Rating"]
)

# Create Word document
doc = Document()

style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)

# Report title
title = doc.add_heading(
    "Hotel Recommendation for Travelers", 0
)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph(
    "Performance Evaluation and Analysis Report"
)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph("Course: Business Intelligence")
doc.add_paragraph("Team: Rage Against the Machine")
doc.add_paragraph(
    "Responsibility: Performance Evaluation and Analysis"
)
doc.add_paragraph("Date: December 2026")

# Section 1
doc.add_heading("1. Evaluation Objective", level=1)

doc.add_paragraph(
    "The objective of this evaluation is to examine "
    "the effectiveness of the hotel recommendation "
    "system in supporting travelers' decision-making. "
    "The evaluation compares two ranking strategies: "
    "lowest price first and highest guest rating first."
)

doc.add_paragraph(
    "The analysis also investigates whether a minimum "
    "review count filter can reduce recommendations "
    "based on very limited guest feedback."
)

# Section 2
doc.add_heading("2. Experimental Methodology", level=1)

doc.add_paragraph(
    "Nine tests were conducted using the updated "
    "hotel recommendation system. The experiments "
    "used historical accommodation prices for "
    "February 27-28, 2025, with two adults and one room."
)

doc.add_paragraph(
    "Four destination-budget scenarios were evaluated: "
    "Tokyo with budgets of $100 and $140, and Seoul "
    "with budgets of $50 and $70. Each scenario "
    "compared the top three recommendations under "
    "both ranking strategies."
)

doc.add_paragraph(
    "An additional experiment applied a minimum "
    "review count of 20 to the Seoul $70 scenario."
)

# Section 3
doc.add_heading("3. Evaluation Metrics", level=1)

metrics = [
    "Budget compliance rate",
    "Average hotel price",
    "Average guest rating",
    "Number of eligible hotels",
    "Recommendation overlap",
    "Minimum review count compliance"
]

for metric in metrics:
    doc.add_paragraph(metric, style="List Bullet")

# Section 4
doc.add_heading("4. Experimental Results", level=1)

table = doc.add_table(rows=1, cols=7)
table.style = "Table Grid"

headers = [
    "Test",
    "City",
    "Budget",
    "Strategy",
    "Eligible",
    "Avg. Price",
    "Avg. Rating"
]

for cell, header in zip(table.rows[0].cells, headers):
    cell.text = header

for _, row in df.iterrows():
    cells = table.add_row().cells

    values = [
        str(row["Test_ID"]),
        row["Destination"],
        f"${row['Budget_USD']:.0f}",
        row["Strategy"],
        str(row["Eligible_Hotels"]),
        f"${row['Average_Price_USD']:.2f}",
        f"{row['Average_Rating']:.2f}"
    ]

    for cell, value in zip(cells, values):
        cell.text = value

doc.add_paragraph(
    "Note: Test 5 applies a minimum review count of 20. "
    "All other tests use no minimum review threshold."
)

doc.add_paragraph(
    f"A total of {total_tests} tests produced "
    f"{total_results} recommendation entries. "
    f"All {within_budget} entries satisfied their "
    f"respective budget constraints, resulting in "
    f"a budget compliance rate of {compliance:.2f}%."
)

doc.add_paragraph(
    "The two ranking strategies had no overlapping "
    "Top 3 properties within any of the four baseline "
    "scenarios, as verified from the experiment screenshots."
)

# Section 5
doc.add_heading("5. Ranking Strategy Analysis", level=1)

doc.add_picture(
    str(output / "average_price.png"),
    width=Inches(5.8)
)

doc.add_paragraph(
    "Figure 1. Average hotel price comparison."
).alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "The highest-rating strategy produced a higher "
    "average price in all four baseline scenarios. "
    "This demonstrates the observed trade-off between "
    "accommodation cost and guest rating."
)

doc.add_picture(
    str(output / "average_rating.png"),
    width=Inches(5.8)
)

doc.add_paragraph(
    "Figure 2. Average guest rating comparison."
).alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    "The highest-rating strategy achieved higher "
    "average guest ratings in all four scenarios. "
    "For Tokyo with a $140 budget, the average "
    "rating increased from 7.23 to 9.37, while "
    "the average price increased from $50.67 to $114.00."
)

doc.add_paragraph(
    "For Seoul with a $70 budget, the average rating "
    "increased from 5.70 to 10.00, while the average "
    "price increased from $16.00 to $50.33."
)

# Section 6
doc.add_heading("6. Minimum Review Count Analysis", level=1)

doc.add_picture(
    str(output / "minimum_reviews.png"),
    width=Inches(5.8)
)

doc.add_paragraph(
    "Figure 3. Impact of the minimum review count filter."
).alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph(
    f"Applying a minimum review count of 20 reduced "
    f"the number of eligible hotels from "
    f"{before['Eligible_Hotels']} to "
    f"{after['Eligible_Hotels']}, representing "
    f"a reduction of {reduction:.2f}%."
)

doc.add_paragraph(
    f"The average price increased by ${price_change:.2f}, "
    f"while the average rating changed by "
    f"{rating_change:.2f} points."
)

doc.add_paragraph(
    "Before filtering, the three highest-rated "
    "properties had only 19, 4, and 1 reviews. "
    "After filtering, the recommended properties "
    "had 67, 473, and 259 reviews."
)

doc.add_paragraph(
    "All three recommendations satisfied the minimum "
    "review requirement. The filter provides a larger "
    "basis of guest feedback, although it does not "
    "guarantee higher customer satisfaction."
)

# Section 7
doc.add_heading("7. Business Intelligence Implications", level=1)

doc.add_paragraph(
    "The recommendation system transforms historical "
    "hotel listing data into actionable information "
    "for travelers. Users can compare affordability, "
    "guest ratings, and review counts according to "
    "their preferences and budget constraints."
)

doc.add_paragraph(
    "The system supports transparent decision-making "
    "by presenting alternative ranking strategies "
    "and their measurable trade-offs."
)

# Section 8
doc.add_heading("8. Limitations and Future Work", level=1)

limitations = [
    "The dataset contains historical prices rather "
    "than real-time hotel availability.",

    "The dataset represents a free-cancellation subset "
    "of hotel listings.",

    "High guest ratings may be based on limited "
    "review counts.",

    "The evaluation covers only two destinations "
    "and four baseline budget scenarios.",

    "Actual booking behavior and customer "
    "satisfaction were not measured.",

    "Execution time and memory consumption "
    "were not evaluated."
]

for item in limitations:
    doc.add_paragraph(item, style="List Bullet")

doc.add_paragraph(
    "Future improvements may include weighted guest "
    "ratings, additional destinations, location-based "
    "filtering, real-time pricing, and evaluation "
    "using actual traveler preferences."
)

# Section 9
doc.add_heading("9. Conclusion", level=1)

doc.add_paragraph(
    "The nine experimental tests confirmed that "
    "all displayed recommendations satisfied their "
    "specified budget constraints. The results "
    "demonstrated consistent differences between "
    "price-first and rating-first strategies."
)

doc.add_paragraph(
    "The minimum review count filter also excluded "
    "properties with very limited guest feedback. "
    "Overall, the evaluated system demonstrates "
    "the practical value of Business Intelligence "
    "in supporting hotel selection decisions."
)

# Section 10
doc.add_heading("10. Experimental Evidence", level=1)

doc.add_paragraph(
    "The evaluation is supported by nine screenshots "
    "captured during actual system testing. "
    "The CSV dataset and Python-generated charts "
    "are provided as supplementary materials."
)

# Save report
report_path = output / "Evaluation_Report.docx"
doc.save(report_path)

print("=" * 55)
print("PERFORMANCE EVALUATION REPORT COMPLETED")
print("=" * 55)
print(f"Total tests: {total_tests}")
print(f"Total recommendations: {total_results}")
print(f"Budget compliance: {compliance:.2f}%")
print(f"Candidate reduction: {reduction:.2f}%")
print("\nWord report generated successfully.")
print(f"Report location: {report_path}")
