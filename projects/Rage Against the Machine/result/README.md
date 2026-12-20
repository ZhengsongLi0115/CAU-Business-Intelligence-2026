\# Hotel Recommendation – Performance Evaluation and Analysis



\## 1. Project Information



\- \*\*Course:\*\* Business Intelligence

\- \*\*University:\*\* Chung-Ang University

\- \*\*Team:\*\* Rage Against the Machine

\- \*\*Author:\*\* Zhengsong Li (이정송)

\- \*\*Responsibility:\*\* Performance Evaluation and Analysis

\- \*\*Date:\*\* December 2026



\## 2. Overview



This evaluation examines the performance of the hotel recommendation system in supporting travelers' decision-making based on hotel prices, guest ratings, budgets, and review counts.



The evaluation compares two recommendation strategies:



\- Lowest Price First

\- Highest Guest Rating First



It also analyzes the impact of applying a minimum review count filter.



\## 3. Experimental Scenarios



A total of nine tests were conducted using the updated hotel recommendation system.



| Test | Destination | Budget | Ranking Strategy | Minimum Reviews |

|---|---|---:|---|---:|

| 1-1 | Tokyo | $100 | Lowest Price | 0 |

| 1-2 | Tokyo | $100 | Highest Rating | 0 |

| 2-1 | Tokyo | $140 | Lowest Price | 0 |

| 2-2 | Tokyo | $140 | Highest Rating | 0 |

| 3-1 | Seoul | $50 | Lowest Price | 0 |

| 3-2 | Seoul | $50 | Highest Rating | 0 |

| 4-1 | Seoul | $70 | Lowest Price | 0 |

| 4-2 | Seoul | $70 | Highest Rating | 0 |

| 5 | Seoul | $70 | Highest Rating | 20 |



Each test displays the Top 3 recommended hotels.



\## 4. Evaluation Metrics



\- Budget Compliance Rate

\- Average Hotel Price

\- Average Guest Rating

\- Number of Eligible Hotels

\- Recommendation Overlap

\- Minimum Review Count Compliance



\## 5. Main Results



\- Total experimental tests: 9

\- Total recommendation entries: 27

\- Budget compliance rate: 100%

\- Higher average ratings under the rating-first strategy: 4 out of 4 baseline scenarios

\- Eligible hotels before minimum review filtering: 300

\- Eligible hotels after minimum review filtering: 238

\- Candidate reduction: 20.67%

\- Average price change after filtering: +$11.00

\- Average rating change after filtering: -0.47 points



The results demonstrate a consistent trade-off between hotel prices and guest ratings.



\## 6. Requirements



\- Python 3.12 (used for this evaluation)

\- pandas

\- matplotlib

\- python-docx



Install the required libraries:



&#x20;   python -m pip install pandas matplotlib python-docx



\## 7. How to Run



Run the following Python scripts in order.



\*\*Step 1: Generate experimental results\*\*



&#x20;   python evaluation\_analysis.py



\*\*Step 2: Generate comparison charts\*\*



&#x20;   python generate\_charts.py



\*\*Step 3: Generate the English evaluation report\*\*



&#x20;   python generate\_report.py



The scripts process recorded experimental results and generate the evaluation materials automatically. They do not rerun the original hotel recommendation algorithm.



\## 8. File Description



| File | Description |

|---|---|

| evaluation\_analysis.py | Experimental data processing and statistical analysis |

| generate\_charts.py | Automatic generation of comparison charts |

| generate\_report.py | Automatic generation of the English Word report |

| evaluation\_results.csv | Recorded experimental results |

| average\_price.png | Average hotel price comparison |

| average\_rating.png | Average guest rating comparison |

| minimum\_reviews.png | Minimum review count analysis |

| Evaluation\_Report.docx | Performance evaluation and analysis report |

| screenshots/ | Nine experimental screenshots |

| README.md | Evaluation documentation and execution instructions |



\## 9. Data Source



Bright Data – Booking.com Listings, free-cancellation subset.



https://huggingface.co/datasets/BrightData/Booking.com-Listings



Booking conditions:



\- February 27–28, 2025

\- Two adults

\- One room

\- Currency: USD



\## 10. Business Intelligence Value



The system transforms historical hotel listing data into actionable information. It helps travelers compare affordability, guest ratings, and review counts to make more informed hotel selection decisions.



\## 11. Limitations



\- Historical prices rather than real-time prices.

\- Free-cancellation listings only.

\- Limited experimental destinations and budget scenarios.

\- No actual traveler click or booking data.

\- Customer satisfaction was not measured.

\- Execution time and memory consumption were not evaluated.



The budget compliance rate should not be interpreted as recommendation accuracy.



\## 12. Conclusion



The evaluation demonstrates that the hotel recommendation system supports budget-constrained hotel selection and provides meaningful comparisons between ranking strategies.



The minimum review count filter provides a more substantial basis of guest feedback by excluding properties with very few reviews.



\## 13. Individual Contribution



\- Conducted nine experimental tests.

\- Collected experimental screenshots.

\- Evaluated budget compliance and recommendation results.

\- Analyzed price and rating trade-offs.

\- Evaluated the minimum review count filter.

\- Developed Python scripts for statistical analysis.

\- Generated comparison charts and an English evaluation report.



\## 14. Project Repository



https://github.com/Zn-yue/hotel-recommendation

