# GitHub Upload Guide

## 1. Files Safe to Upload

You can upload:

- README.md
- docs/
- src/
- scripts/
- examples/
- requirements.txt
- pyproject.toml
- .env.example
- .gitignore

## 2. Files Not to Upload

Do not upload:

- `.env`
- API keys
- Email passwords
- Real customer data if confidential
- Internal company files
- Private product lists if they contain restricted information

## 3. Suggested Repository Name

```text
customer-feedback-early-warning-system
```

or

```text
apparel-supply-chain-feedback-alert
```

## 4. Suggested GitHub Description

```text
A supply chain analytics project that monitors customer reviews, detects negative product feedback, and sends early warning reports for QA and production teams.
```

## 5. Suggested Portfolio Summary

This project connects customer feedback with supply chain decision-making. It collects online product reviews, filters negative comments, uses GPT to classify product issues, and sends an alert report to support faster QA and production response.

## 6. Basic Git Commands

```bash
git init
git add .
git commit -m "Initial portfolio project"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```
