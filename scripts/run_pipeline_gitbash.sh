#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

if [ -d ".venv" ]; then
  source .venv/Scripts/activate
fi

python -m uniqlo_feedback_alert.cli \
  --product-list "Product List.xlsx" \
  --countries AU CA CN FR HK ID IN JP KR MY PH SG TH TW UK US VN \
  --headless \
  --send-mail
