import re

def get_words(text: str) -> set[str]:
    """Возвращает множество слов текста в нижнем регистре."""
    return set(re.findall(r"[А-Яа-яЁёA-Za-z]+", text.lower()))

text1 = "Python удобен для обработки текста и анализа данных."
text2 = "Python также удобен для анализа данных и машинного обучения."

words1 = get_words(text1)
words2 = get_words(text2)
common = words1 & words2

print(f"Первый текст:  {text1}")
print(f"Второй текст:  {text2}")
print(f"\nУникальных слов в первом тексте:  {len(words1)}")
print(f"Уникальных слов во втором тексте: {len(words2)}")
print(f"Общих слов: {len(common)}")
print("Общие слова:", ", ".join(sorted(common)))
