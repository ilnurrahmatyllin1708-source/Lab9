def anagram_key(word: str) -> str:
    """Возвращает ключ из отсортированных букв слова."""
    return "".join(sorted(ch.lower() for ch in word if ch.isalpha()))

def group_anagrams(words: list[str]) -> tuple[dict[str, list[str]], int]:
    """Группирует анаграммы и считает строки без букв."""
    groups: dict[str, list[str]] = {}
    skipped = 0
    for word in words:
        key = anagram_key(word)
        if not key:
            skipped += 1
            continue
        groups.setdefault(key, []).append(word)
    return groups, skipped

words = [
    "Стол", "стол", "Стол!", "СЛОН", "нос", "сон",
    "Кот", "ток", "кто", "", "   ", "!?!", "Ёж",
]
groups, skipped = group_anagrams(words)

print("Группы анаграмм (два слова и более):")
group_count = 0
for key, group in sorted(groups.items()):
    if len(group) > 1:
        group_count += 1
        print(f"{key}: {group}")

print(f"\nНайдено групп: {group_count}")
print(f"Пропущено строк без букв: {skipped}")
