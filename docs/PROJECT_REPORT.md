# Project Report: Customer Feedback Early Warning System for Apparel Supply Chain

## 1. Problem

In apparel supply chain operations, online customer reviews are an important source of market feedback. They can reveal quality issues related to fabric, sizing, fit, sewing, color, comfort, or durability.

The challenge is that reviews are spread across many markets and written in different languages. Manual checking is slow, inconsistent, and difficult to scale.

This creates a business risk: when customer complaints are captured too late, the same issue may continue to affect current production, repeat production, or upcoming purchase decisions.

## 2. Project Purpose

The purpose of this project is to build a simple early warning system that helps Supply Chain, QA, Merchandising, and Production teams detect negative customer feedback faster.

The system collects reviews, filters low ratings, analyzes comments, and sends a daily alert report.

## 3. Previous Situation

Before restructuring, the process was split into many country-level scripts. Each country had a separate file, even though most of the logic was similar.

This made the project harder to maintain because every change had to be repeated in many places.

## 4. Restructured Approach

The project was restructured into one common workflow:

```text
Collect reviews → Clean data → Filter negative reviews → Analyze issue → Send report → Run automatically
```

Only market-specific settings are separated. The main process stays the same for all countries.

## 5. Business Rules

The project follows these business rules:

- Monitor selected products from the product list.
- Collect reviews by market.
- Keep low-rating reviews for priority checking.
- Focus on recent feedback.
- Translate comments when needed.
- Use GPT to identify the product issue.
- Send the final report to responsible users.

## 6. Key Output

The main output is an Excel report showing:

- Market
- Style
- Product ID
- Product name
- Rating
- Review comment
- Product issue category
- Issue keywords
- Short summary of the issue

## 7. Business Impact

The project supports:

- Faster customer complaint capture.
- Earlier issue visibility for QA and Production.
- Better prioritization of product problems.
- Reduced manual monitoring effort.
- Stronger connection between customer feedback and production decision-making.
- Lower risk that repeated product issues continue into current or future production.

## 8. Portfolio Value

This project demonstrates how supply chain professionals can use automation and AI to improve operational visibility.

It is not only a data project. It is a practical example of connecting customer feedback with supply chain risk management.
