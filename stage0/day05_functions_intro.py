def analyze_text(text, top_n=3):
    
    words = text.lower().split()
    unique_words = set(words)
    counts  = {}
    for word in words:
        counts[word] = counts.get(word,0)+1

    sorted_words = sorted(counts.items(), key=lambda item:item[1], reverse=True)

    top_words = sorted_words[:top_n]

    return len(words), len(unique_words), top_words

text = "python is fun and python is powerful and ai uses python"
a1,b1,c1 = analyze_text(text)
a2,b2,c2 = analyze_text(text,top_n=2)
print(a1,b1,c1)
print(a2,b2,c2)