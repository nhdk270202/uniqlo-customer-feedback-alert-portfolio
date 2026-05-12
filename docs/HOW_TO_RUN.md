# How to Run This Project

This file contains the detailed running guide. The README is kept simple for portfolio readers.

## 1. Prepare Your Computer

Install:

- Python 3.10 or newer
- Google Chrome
- Git Bash for Windows

Check Python:

```bash
python --version
```

## 2. Open the Project Folder

Example location:

```text
D:/uniqlo-customer-feedback-alert
```

Open Git Bash and move to the project folder:

```bash
cd /d/uniqlo-customer-feedback-alert
```

## 3. Create a Python Environment

```bash
python -m venv .venv
source .venv/Scripts/activate
```

## 4. Install Required Packages

```bash
pip install -r requirements.txt
pip install -e .
```

## 5. Prepare Product List

Create a file named:

```text
Product List.xlsx
```

Put it in the main project folder.

Required columns:

| Column | Meaning |
|---|---|
| Thị trường | Market code, such as VN, JP, US |
| Link | Product link |
| Mã sp | Product ID |
| Style | Product style |

A simple CSV template is available here:

```text
examples/Product_List_Template.csv
```

You can use it as a reference and save your final file as Excel.

## 6. Create Environment File

Copy the example file:

```bash
cp .env.example .env
```

Open `.env` and fill in your information:

```text
OPENAI_API_KEY=your_openai_api_key_here
EMAIL_SENDER=your_email@gmail.com
EMAIL_APP_PASSWORD=your_gmail_app_password_here
EMAIL_RECEIVER=receiver@example.com
```

Never upload `.env` to GitHub.

## 7. Run Full Process

Run all steps: collect data, process reviews, analyze comments, and send email.

```bash
python -m uniqlo_feedback_alert.cli --product-list "Product List.xlsx" --countries AU CA CN FR HK ID IN JP KR MY PH SG TH TW UK US VN --headless --send-mail
```

## 8. Run Without Email

Use this when you want to check the Excel result first.

```bash
python -m uniqlo_feedback_alert.cli --product-list "Product List.xlsx" --countries AU CA CN FR HK ID IN JP KR MY PH SG TH TW UK US VN --headless
```

## 9. Run Without GPT

Use this when you only want to collect and filter low-rating reviews.

```bash
python -m uniqlo_feedback_alert.cli --product-list "Product List.xlsx" --countries AU CA CN FR HK ID IN JP KR MY PH SG TH TW UK US VN --headless --skip-gpt
```

## 10. Run by Git Bash Script

```bash
bash scripts/run_pipeline_gitbash.sh
```

## 11. Auto Run on Windows

Use Windows Task Scheduler.

Recommended setup:

| Field | Value |
|---|---|
| Program/script | `C:\Program Files\Git\bin\bash.exe` |
| Add arguments | `scripts/run_pipeline_gitbash.sh` |
| Start in | Your project folder path |

Example:

```text
Start in: D:\uniqlo-customer-feedback-alert
```

## 12. Check Output

Final report:

```text
data/processed/negative_reviews_analyzed.xlsx
```

Raw market files:

```text
data/raw/
```

Processed files:

```text
data/processed/
```

## 13. Common Issues

### Chrome does not open

Make sure Google Chrome is installed.

### No email is sent

Check `.env` values and Gmail app password.

### GPT analysis does not run

Check `OPENAI_API_KEY` in `.env`.

### No reviews collected

Possible causes:

- Product link is unavailable.
- Website layout changed.
- Product has no reviews.
- Internet connection is unstable.
