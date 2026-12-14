import re
from collections import Counter

def count_words(text: str) -> Counter[str]:
    """Возвращает счётчик слов текста."""
    words = re.findall(r"[А-Яа-яЁёA-Za-z]+", text.lower())
    return Counter(words)

text = "Python удобен для текста. Python удобен для данных. Python помогает."
counts = count_words(text)
most_word, most_count = counts.most_common(1)[0]

print(f"Текст: {text}")
print(f"Всего слов: {sum(counts.values())}, уникальных: {len(counts)}")
print("\nЧастота слов:")
for word, count in counts.most_common():
    print(f"{word:<12} {count}")

print(f"\nСамое частое слово: «{most_word}» (частота: {most_count})")
