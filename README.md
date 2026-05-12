# UNIQLO Customer Feedback Early Warning System

## Project Overview

This project is a **Supply Chain / QA portfolio project** designed to monitor customer complaints from UNIQLO online reviews across multiple markets.

The goal is not only to collect reviews, but to turn scattered customer comments into an **early warning signal** for product, quality, merchandising, and production teams.

When negative feedback is captured faster, the team can react earlier and reduce the risk that the same issue continues affecting **current production, repeat orders, material decisions, and future product improvement**.

---

## Business Problem

In apparel supply chain operations, customer reviews often reveal product issues after products have already reached the market.

However, customer feedback is usually difficult to use because:

- Reviews are spread across many country websites.
- Comments are written in different languages.
- Negative reviews are mixed with normal or positive reviews.
- Product issues such as fabric, fit, size, color, sewing, durability, and comfort are hidden inside free-text comments.
- Manual checking is slow and easy to miss.
- Slow detection can allow the same issue to continue affecting current production or upcoming production plans.

For a supply chain team, this creates a gap between **market feedback** and **production response**.

---

## Why This Project Matters

This project supports a faster feedback loop:

```text
Customer complaint → Product issue classification → Alert report → Team review → Production / QA action
```

The key value is **speed**.

Instead of waiting for manual review collection, the system captures low-rating customer comments, summarizes the product issue, and sends an alert report. This helps the team detect repeated complaints earlier and prevent the issue from spreading into ongoing or future production.

---

## Main Objective

Build a simple monitoring workflow that can:

1. Collect product reviews from multiple markets.
2. Keep only low-rating reviews.
3. Translate and standardize comments.
4. Use GPT to identify the product issue mentioned by customers.
5. Create a clear Excel alert report.
6. Send the report by email.
7. Run automatically on a schedule.

---

## Business Flow

```text
Product List
    ↓
Customer Review Collection
    ↓
Low Rating Review Filter
    ↓
Comment Translation & Cleaning
    ↓
GPT Product Issue Analysis
    ↓
Daily Alert Report
    ↓
Email Notification
    ↓
Supply Chain / QA / Production Follow-up
```

---

## What the Report Helps Answer

The final report is designed for business users. It helps answer:

- Which product received negative feedback?
- Which market reported the issue?
- What did the customer complain about?
- Is the issue related to fabric, size, fit, color, sewing, durability, or another product attribute?
- Does the issue require QA, merchandising, material, or production review?
- Is there a risk that the issue may affect current or upcoming production?

---

## Expected Business Outcome

This project helps improve the customer feedback response process by:

- Reducing manual review checking time.
- Increasing speed of complaint detection.
- Standardizing customer comment analysis.
- Highlighting product issues earlier.
- Supporting faster communication between Supply Chain, QA, Merchandising, and Production.
- Reducing the risk of repeated product issues continuing into current production.
- Creating a data-driven portfolio example for supply chain digital transformation.

---

## Example Use Case

A product receives several low-rating reviews in different markets.

Customers mention that the fabric is too thin, the size is inconsistent, or the color fades after washing.

Without this project, the team may only notice the issue after manually checking multiple websites.

With this project, those comments are captured, classified, summarized, and sent as an alert report. The team can then review whether action is needed for quality inspection, material checking, supplier feedback, or production adjustment.

---

## Input

The main input is a product tracking file:

```text
Product List.xlsx
```

It contains the products and market links that need to be monitored.

Typical business fields:

| Field | Meaning |
|---|---|
| Market | Country or market code |
| Product Link | Online product page |
| Product ID | Product code |
| Style | Product style or category |

---

## Output

The main output is an Excel alert report:

```text
data/processed/negative_reviews_analyzed.xlsx
```

The report contains:

| Section | Example Information |
|---|---|
| Product information | Market, style, product ID, product name, product link |
| Review information | Rating, review title, comment, date, size, color, location |
| GPT analysis | Vietnamese translation, product issue, issue keywords, short issue summary |

---

## Portfolio Positioning

This project can be presented as a Supply Chain Analytics / Digital Transformation project.

Recommended portfolio title:

> Customer Feedback Early Warning System for Apparel Supply Chain

Recommended portfolio focus:

- Voice of Customer monitoring
- Quality risk detection
- Production feedback loop
- Multi-market review tracking
- Automated reporting
- GPT-assisted issue classification

---

## Project Structure

```text
uniqlo-customer-feedback-alert/
├── README.md
├── docs/
│   ├── HOW_TO_RUN.md
│   ├── PROJECT_REPORT.md
│   └── GITHUB_UPLOAD_GUIDE.md
├── src/
│   └── uniqlo_feedback_alert/
├── scripts/
│   └── run_pipeline_gitbash.sh
├── data/
│   ├── raw/
│   └── processed/
├── examples/
│   └── Product_List_Template.csv
├── requirements.txt
├── .env.example
└── .gitignore
```

The technical setup and running instructions are separated here:

```text
docs/HOW_TO_RUN.md
```

