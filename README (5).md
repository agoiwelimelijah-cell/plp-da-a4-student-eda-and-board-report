# Student Performance EDA and Duka Electronics Board Report

Repository: `plp-da-a4-student-eda-and-board-report`

This repository delivers two analytics engagements:
1. **County Education Office — Student Performance EDA (`student_eda.ipynb`):** Exploratory analysis of 1,200 learners (`seed 55`) to identify academic risk clusters and guide budget targeting for a county learner-support programme.
2. **Duka Electronics — H1 2026 Board Visual Report & Dashboard (`board_report.ipynb`, `reports/duka_board_report.png`, `dashboard.md`):** A mobile-friendly, single-page executive report and interactive Looker Studio dashboard covering 1,800 H1 2026 transactions (`seed 2026`).

## How to Run

```bash
pip install -r requirements.txt
python generate_data.py
jupyter notebook student_eda.ipynb board_report.ipynb
```

## Five Key EDA Insights (Engagement 1)

1. **County Concentration of Risk:** Overall, **15.8%** of learners (189 of 1,200) fall in the `At Risk` band (<60), led sharply by **Turkana at 60.5% At Risk** (mean 58.95) and **Kisumu at 23.0% At Risk** (mean 67.48), compared with **1.1% in Nairobi** (mean 80.90).
2. **Public vs. Private School Gap:** Public-school students average **68.09** (21.8% At Risk) compared with **83.71** in Private schools (1.1% At Risk), a **15.62-point** raw gap.
3. **Gap Persists Within Equal Attendance & Study Tiers:** Multivariate pivot tables show Private schools still outperform Public schools by **10.27 to 12.65 points** across every attendance band and study-hour quartile, indicating structural resource disparities beyond student effort alone.
4. **Top Predictors of Achievement:** Excluding component subject scores, `attendance_pct` ($r = +0.689$), `study_hours` ($r = +0.612$), and `homework_rate` ($r = +0.525$) correlate most strongly with `average_score`, while `screen_time_hours` correlates negatively ($r = -0.355$).
5. **Study Hours Linear Trend & Gender Parity:** Each additional weekly study hour corresponds to **+1.17 score points** ($R^2 = 0.374$), with diminishing returns above ~27 hrs/week (29 upper outliers). Male (72.86) and Female (72.49) learners perform almost identically.

## Duka Electronics H1 2026 One-Page Board Report

![Duka Electronics H1 2026 Board Report](reports/duka_board_report.png)

## Board Summary

Duka Electronics grew monthly sales by 60% during the first half of 2026, generating KES 160.85 million in total revenue and KES 38.25 million in gross profit across 1,800 orders. However, June profits declined despite record sales volume because aggressive smartphone flash discounts averaged 10%, squeezing smartphone profit margins down to just 5.6%. Meanwhile, laptops delivered 67.1% of total company profit at a healthy 27.4% margin, and audio accessories earned our strongest return at 37.4%, yet high-margin corporate orders remained heavily concentrated in Nairobi. For the second half of 2026, the board should cap smartphone flash discounts at 5% and redirect promotional budgets into bundled laptop-and-audio packages. Simultaneously, expanding our M-Pesa-enabled corporate sales outreach into Nakuru, Kisumu, and Eldoret will strengthen regional margins, diversify revenue beyond Nairobi, and deliver sustainable, higher-quality profit growth across all branches throughout the upcoming half year without relying on costly seasonal price cuts.
