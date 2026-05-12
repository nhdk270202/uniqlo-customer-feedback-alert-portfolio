@echo off
call .venv\Scripts\activate
python -m uniqlo_feedback_alert.cli --product-list "Product List.xlsx" --countries AU CA CN FR HK ID IN JP KR MY PH SG TH TW UK US VN --headless --send-mail
pause
