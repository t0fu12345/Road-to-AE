import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from schemas import DocumentSummary, format_markdown

load_dotenv(override=True)


def summarize_text(content: str) -> DocumentSummary:
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Hãy tóm tắt và trích xuất thông tin từ tài liệu sau:\n\n{content}",
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=DocumentSummary,
        ),
    )
    return response.parsed


def main():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        print("Chưa có api key")
        return

    url = input("Nhập đường dẫn: ")
    file_path = Path(url.strip().strip('"'))
    if not file_path.exists() or not file_path.is_file():
        print("Lỗi tên file")
        return

    content = file_path.read_text(encoding="utf-8")
    try:
        doc = summarize_text(content)
    except Exception as e:
        print(e)
        return

    md = format_markdown(doc)
    print(md)

    out_path = file_path.parent / f"{file_path.stem}_summary.md"
    out_path.write_text(md, encoding="utf-8")
    print(f"Đã lưu kết quả tại: {out_path}")


if __name__ == "__main__":
    main()
