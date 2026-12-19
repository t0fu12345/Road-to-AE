import re

raw_text = """
  Python!!!   is   AWESOME... and   Python is   the BEST language
  to build   AI,   RAG, and   AI Agents!!!
"""

def clean_text(text, stop_words=None):
    if stop_words is None:
        stop_words = {"the","is","a","and","to"}
    text = text.lower()
    text = re.sub(r"[^\w\s]","",text)
    text = re.sub(r"\s+"," ",text).strip()
    words = text.split()
    cleaned_words = [w.lower() for w in words if w not in stop_words]
    return " ".join(cleaned_words), cleaned_words

cleaned_string, cleaned_words = clean_text(raw_text)

counts = {}
for word in cleaned_words:
    counts[word] = counts.get(word,0)+1
repeated_words = {word:count for word,count in counts.items() if count>=2}

print(f"Chuỗi sạch: {cleaned_string}")
print(f"Các từ xuất hiện >= 2 lần: {repeated_words}")