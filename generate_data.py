"""
Data Generators for Assignment 4:
1. County Education Office — Student Performance Dataset (seed 55, n=1,200)
2. Duka Electronics — H1 2026 Sales Dataset (seed 2026, n=1,800)

Outputs:
  - student_performance.csv
  - duka_sales.csv
"""

import csv
import math
import random
from datetime import date, timedelta


def clamp(val: float, low: float, high: float) -> float:
    return max(low, min(high, val))


def generate_student_performance(filename: str = "student_performance.csv", n: int = 1200, seed: int = 55) -> None:
    rng = random.Random(seed)

    counties = ["Nairobi", "Nakuru", "Mombasa", "Kisumu", "Turkana"]
    county_weights = [0.28, 0.20, 0.19, 0.18, 0.15]
    county_effect = {
        "Nairobi": 5.8,
        "Nakuru": 2.4,
        "Mombasa": 0.8,
        "Kisumu": -2.6,
        "Turkana": -7.4,
    }
    county_private_prob = {
        "Nairobi": 0.44,
        "Nakuru": 0.30,
        "Mombasa": 0.32,
        "Kisumu": 0.24,
        "Turkana": 0.14,
    }

    genders = ["Female", "Male"]

    fieldnames = [
        "student_id",
        "gender",
        "school_type",
        "county",
        "attendance_pct",
        "study_hours",
        "homework_rate",
        "screen_time_hours",
        "math_score",
        "english_score",
        "science_score",
    ]

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for i in range(1, n + 1):
            student_id = f"STU-{i:04d}"
            county = rng.choices(counties, weights=county_weights, k=1)[0]
            gender = rng.choice(genders)
            school_type = "Private" if rng.random() < county_private_prob[county] else "Public"

            # Socio-academic baseline latent factor
            base_att = 84.5 if school_type == "Private" else 76.5
            if county == "Turkana":
                base_att -= 6.5
            elif county == "Kisumu":
                base_att -= 2.5
            elif county == "Nairobi":
                base_att += 2.2

            attendance_pct = round(clamp(rng.gauss(base_att, 10.5), 42.0, 100.0), 1)

            # Study hours per week with right-skewed tail & intentional upper outliers
            base_study = 14.5 if school_type == "Private" else 11.4
            base_study += (attendance_pct - 78.0) * 0.12
            if rng.random() < 0.024:
                # Realistic extreme study-hour outliers (36 - 46 hrs/week)
                study_hours = round(rng.uniform(35.5, 45.0), 1)
            else:
                study_hours = round(clamp(rng.gauss(base_study, 4.6), 2.0, 31.0), 1)

            # Homework completion rate (%)
            hw_mean = 76.0 + (attendance_pct - 78.0) * 0.52 + (3.5 if school_type == "Private" else 0.0)
            homework_rate = round(clamp(rng.gauss(hw_mean, 9.8), 25.0, 100.0), 1)

            # Daily recreational screen time (hours/day)
            scr_mean = 3.1 - (study_hours - 12.5) * 0.07 + (0.2 if county == "Nairobi" else 0.0)
            screen_time_hours = round(clamp(rng.gauss(scr_mean, 1.05), 0.4, 7.5), 1)

            # Diminishing returns on study_hours above 26 hrs/wk
            effective_study = min(study_hours, 26.0) + max(0.0, study_hours - 26.0) * 0.15

            school_bonus = 6.4 if school_type == "Private" else 0.0
            gender_bonus_eng = 1.6 if gender == "Female" else -0.8
            gender_bonus_math = -0.5 if gender == "Female" else 0.9

            core_signal = (
                26.5
                + 0.34 * attendance_pct
                + 0.78 * effective_study
                + 0.16 * homework_rate
                - 1.85 * screen_time_hours
                + school_bonus
                + county_effect[county]
            )

            math_score = round(clamp(core_signal + gender_bonus_math + rng.gauss(0, 6.2), 18.0, 99.0), 1)
            english_score = round(clamp(core_signal + 1.4 + gender_bonus_eng + rng.gauss(0, 5.8), 20.0, 99.0), 1)
            science_score = round(clamp(core_signal - 0.6 + rng.gauss(0, 6.0), 18.0, 99.0), 1)

            writer.writerow(
                {
                    "student_id": student_id,
                    "gender": gender,
                    "school_type": school_type,
                    "county": county,
                    "attendance_pct": attendance_pct,
                    "study_hours": study_hours,
                    "homework_rate": homework_rate,
                    "screen_time_hours": screen_time_hours,
                    "math_score": math_score,
                    "english_score": english_score,
                    "science_score": science_score,
                }
            )


def generate_duka_sales(filename: str = "duka_sales.csv", n: int = 1800, seed: int = 2026) -> None:
    rng = random.Random(seed)

    start_date = date(2026, 1, 1)
    # 181 days in H1 2026 (Jan 1 - Jun 30)
    month_weights = {
        1: 0.13,
        2: 0.14,
        3: 0.16,
        4: 0.17,
        5: 0.19,
        6: 0.21,
    }

    regions = ["Nairobi", "Mombasa", "Nakuru", "Kisumu", "Eldoret"]
    region_weights = [0.42, 0.20, 0.15, 0.12, 0.11]

    products = {
        "Smartphones": [
            ("Samsung Galaxy A36", 42000, 0.855),
            ("Tecno Camon 30", 29500, 0.845),
            ("Redmi Note 14", 34000, 0.850),
        ],
        "Laptops": [
            ("HP ProBook 450 G10", 98000, 0.705),
            ("Lenovo ThinkPad E14", 106000, 0.695),
            ("Dell Inspiron 15", 84000, 0.715),
        ],
        "Audio & Accessories": [
            ("JBL Tune 770NC", 14500, 0.620),
            ("Logitech MX Combo", 16000, 0.610),
            ("Anker PowerCore 20K", 7800, 0.600),
        ],
        "TVs & Displays": [
            ("LG 55\" 4K Smart TV", 76000, 0.775),
            ("Hisense 43\" UHD TV", 46000, 0.785),
        ],
        "Home Appliances": [
            ("Ramtons Inverter Fridge", 64000, 0.750),
            ("Bosch Microwave 25L", 23500, 0.735),
        ],
    }
    categories = list(products.keys())

    payment_methods = ["M-Pesa", "Card", "Bank Transfer", "Cash"]

    fieldnames = [
        "order_id",
        "date",
        "month",
        "region",
        "channel",
        "category",
        "product_name",
        "customer_segment",
        "payment_method",
        "units_sold",
        "unit_price_kes",
        "discount_pct",
        "revenue_kes",
        "cost_kes",
        "profit_kes",
        "margin_pct",
    ]

    # Build day pool weighted by month_weights
    all_days = [start_date + timedelta(days=d) for d in range(181)]
    day_weights = [month_weights[d.month] for d in all_days]

    rows = []
    for i in range(1, n + 1):
        tx_date = rng.choices(all_days, weights=day_weights, k=1)[0]
        month_label = tx_date.strftime("%Y-%m")
        region = rng.choices(regions, weights=region_weights, k=1)[0]

        # Channel mix varies by region
        if region == "Nairobi":
            channel = rng.choices(["In-Store", "Online", "Corporate B2B"], weights=[0.36, 0.38, 0.26], k=1)[0]
        elif region in ("Mombasa", "Nakuru"):
            channel = rng.choices(["In-Store", "Online", "Corporate B2B"], weights=[0.50, 0.36, 0.14], k=1)[0]
        else:
            channel = rng.choices(["In-Store", "Online", "Corporate B2B"], weights=[0.66, 0.27, 0.07], k=1)[0]

        # Category mix shifts by channel and month
        if channel == "Corporate B2B":
            cat = rng.choices(categories, weights=[0.18, 0.48, 0.22, 0.08, 0.04], k=1)[0]
        elif tx_date.month == 6:
            # June smartphone promo surge
            cat = rng.choices(categories, weights=[0.48, 0.15, 0.16, 0.11, 0.10], k=1)[0]
        else:
            cat = rng.choices(categories, weights=[0.34, 0.20, 0.21, 0.13, 0.12], k=1)[0]

        product_name, base_price, cost_ratio = rng.choice(products[cat])

        # Customer segment
        if channel == "Corporate B2B":
            segment = rng.choices(["SME", "Enterprise"], weights=[0.58, 0.42], k=1)[0]
            units_sold = rng.randint(2, 6) if cat in ("Smartphones", "Laptops", "Audio & Accessories") else rng.randint(1, 3)
        else:
            segment = rng.choices(["Consumer", "SME"], weights=[0.82, 0.18], k=1)[0]
            units_sold = rng.choices([1, 2, 3], weights=[0.74, 0.20, 0.06], k=1)[0]

        # Payment method
        if channel == "Online":
            payment = rng.choices(payment_methods, weights=[0.72, 0.22, 0.06, 0.00], k=1)[0]
        elif channel == "Corporate B2B":
            payment = rng.choices(payment_methods, weights=[0.22, 0.18, 0.60, 0.00], k=1)[0]
        else:
            payment = rng.choices(payment_methods, weights=[0.56, 0.18, 0.05, 0.21], k=1)[0]

        # Discount logic: heavy smartphone discounting in May-June erodes margins
        discount_pct = 0.0
        if cat == "Smartphones":
            if tx_date.month == 6:
                discount_pct = rng.choice([8.0, 10.0, 12.0])
            elif tx_date.month == 5:
                discount_pct = rng.choice([5.0, 8.0])
            else:
                discount_pct = rng.choice([0.0, 3.0, 5.0])
        elif channel == "Corporate B2B":
            discount_pct = rng.choice([2.0, 4.0, 5.0])
        else:
            discount_pct = rng.choice([0.0, 0.0, 2.0, 4.0])

        unit_price = round(base_price * rng.uniform(0.98, 1.02), -1)
        gross_rev = unit_price * units_sold
        revenue_kes = round(gross_rev * (1.0 - discount_pct / 100.0), 2)
        cost_kes = round(gross_rev * cost_ratio * rng.uniform(0.985, 1.015), 2)
        profit_kes = round(revenue_kes - cost_kes, 2)
        margin_pct = round((profit_kes / revenue_kes) * 100.0, 2) if revenue_kes > 0 else 0.0

        rows.append(
            {
                "order_id": f"DK-{i:05d}",
                "date": tx_date.isoformat(),
                "month": month_label,
                "region": region,
                "channel": channel,
                "category": cat,
                "product_name": product_name,
                "customer_segment": segment,
                "payment_method": payment,
                "units_sold": units_sold,
                "unit_price_kes": unit_price,
                "discount_pct": discount_pct,
                "revenue_kes": revenue_kes,
                "cost_kes": cost_kes,
                "profit_kes": profit_kes,
                "margin_pct": margin_pct,
            }
        )

    rows.sort(key=lambda r: (r["date"], r["order_id"]))
    for idx, r in enumerate(rows, start=1):
        r["order_id"] = f"DK-2026-{idx:04d}"

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    generate_student_performance("student_performance.csv", n=1200, seed=55)
    generate_duka_sales("duka_sales.csv", n=1800, seed=2026)
    print("Generated student_performance.csv (1,200 rows, seed=55) and duka_sales.csv (1,800 rows, seed=2026).")
