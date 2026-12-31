from pydantic import BaseModel, Field, ValidationError


class DocumentSummary(BaseModel):
    title: str = Field(...)
    summary: str = Field(min_length=10)
    key_points: list[str] = Field(min_length=1, max_length=5)
    action_items: list[str] = []
    confidence_score: float = Field(ge=0.0, le=1.0)
    author: str | None = None


def format_markdown(doc: DocumentSummary) -> str:
    lines = [
        f"# {doc.title}",
        f"{doc.author or 'Ẩn danh'} | {doc.confidence_score}",
        "## Tóm tắt",
        f"{doc.summary}",
        "## Ý chính",
    ]
    for point in doc.key_points:
        lines.append(f"- {point}")
    lines.append("## Việc cần làm")
    for item in doc.action_items:
        lines.append(f"- [ ] {item}")

    return "\n".join(lines)


if __name__ == "__main__":
    valid_json = """
    {
        "title": "Học Python AI",
        "summary": "Tài liệu hướng dẫn Pydantic và Structured Output.",
        "key_points": ["Hiểu BaseModel", "Validate dữ liệu tự động"],
        "action_items": ["Xong Ngày 13", "Lấy Gemini API Key"],
        "confidence_score":0.95,
        "author": "Nam"
    }
    """

    try:
        doc = DocumentSummary.model_validate_json(valid_json)
        print(format_markdown(doc))
    except ValidationError as e:
        print(f"Lỗi validation: {e}")
