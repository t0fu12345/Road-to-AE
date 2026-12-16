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

sorted_words = sorted(counts.items(), key=lambda item:item[1], reverse=True)

print("Top 5 từ xuất hiện nhiều nhất")
for i, (word,count) in enumerate(sorted_words[:5], start=1):
    print(f"{i}. {word} xuất hiện {count} lần")
