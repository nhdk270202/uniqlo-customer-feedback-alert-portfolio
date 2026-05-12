from __future__ import annotations

import os
import time
from pathlib import Path

import pandas as pd
from openai import OpenAI

PROMPT_HEADER = """Đây là đánh giá của khách hàng về sản phẩm từ trang web của Uniqlo. Hãy phân tích và trả kết quả về đúng 4 dòng:
Dòng 1: Dịch toàn bộ nội dung đánh giá sang tiếng Việt tự nhiên, sát nghĩa. Nếu đánh giá gốc đã bằng tiếng Việt, giữ nguyên.
Dòng 2: Xác định khía cạnh bị lỗi của sản phẩm, mang tính tiêu cực, dưới dạng cụm danh từ. Chỉ lấy lỗi kỹ thuật sản phẩm, không lấy dịch vụ, cảm xúc, sở thích, hoàn cảnh sử dụng hoặc đặc điểm người dùng.
Dòng 3: Trích xuất từ khóa liên quan trực tiếp đến khía cạnh bị chê ở dòng 2, viết song ngữ gốc + tiếng Việt và phân tách bằng dấu gạch chéo.
Dòng 4: Tóm tắt vấn đề cụ thể của sản phẩm dựa trên đánh giá gốc, không đưa từ 'khách hàng', không suy đoán nguyên nhân/hậu quả.
Yêu cầu: chỉ trả về 4 dòng, không số thứ tự, không markdown, không nhãn, không giải thích. Nếu không đủ thông tin cho một dòng, để dòng đó trống."""

LABEL_PREFIXES = [
    "Từ khóa:", "Khía cạnh:", "Giải thích:", "Keywords:", "Aspect:", "Explanation:",
    "Cột 1:", "Cột 2:", "Cột 3:", "Cột 4:", "Dòng 1:", "Dòng 2:", "Dòng 3:", "Dòng 4:",
]


def clean_four_lines(text: str) -> list[str]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    clean = []
    for line in lines:
        for prefix in LABEL_PREFIXES:
            if line.lower().startswith(prefix.lower()):
                line = line[len(prefix):].strip()
        if len(line) > 2 and line[:2] in ["1.", "2.", "3.", "4.", "1:", "2:", "3:", "4:"]:
            line = line[2:].strip()
        if line.startswith("- "):
            line = line[2:].strip()
        clean.append(line)
    while len(clean) < 4:
        clean.append("")
    return clean[:4]


class GPTReviewAnalyzer:
    def __init__(self, model: str = "gpt-4o-mini", api_key: str | None = None, sleep_seconds: float = 0.0):
        self.model = model
        self.client = OpenAI(api_key=api_key or os.getenv("OPENAI_API_KEY"))
        self.sleep_seconds = sleep_seconds

    def analyze_comment(self, comment: str) -> list[str]:
        comment = (comment or "")[:500]
        if not comment.strip():
            return ["", "", "", ""]
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You analyze product reviews with strict structured output."},
                {"role": "user", "content": f"{PROMPT_HEADER}\n\nĐánh giá: {comment}"},
            ],
            temperature=0.2,
            max_tokens=500,
            timeout=60,
        )
        if self.sleep_seconds:
            time.sleep(self.sleep_seconds)
        return clean_four_lines(response.choices[0].message.content or "")


def analyze_file(input_file: str | Path, output_file: str | Path, model: str = "gpt-4o-mini") -> Path:
    df = pd.read_excel(input_file) if str(input_file).lower().endswith((".xlsx", ".xls")) else pd.read_csv(input_file)
    analyzer = GPTReviewAnalyzer(model=model)
    rows = [analyzer.analyze_comment(x) for x in df.get("Comment", pd.Series(dtype=str)).fillna("").astype(str)]
    df["Comment (Vietnamese Translation)"] = [r[0] for r in rows]
    df["Review Aspect"] = [r[1] for r in rows]
    df["Review Keywords (Original / Vietnamese)"] = [r[2] for r in rows]
    df["Detailed Explanation (Vietnamese)"] = [r[3] for r in rows]
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(output_file, index=False)
    return output_file
