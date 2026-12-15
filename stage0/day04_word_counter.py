text = "python is fun and python is powerful and ai uses python"
words = text.lower().split()
unique_words = set(words)
counts  = {}
for word in words:
    counts[word] = counts.get(word,0)+1
print(f"Số chữ là {len(words)}")
print(f"Số chữ ko lặp là {len(unique_words)}")
for word,count in counts.items():
    print(f"{word} xuất hiện {count} lần")