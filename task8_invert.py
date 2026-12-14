def invert_dict(data: dict[str, int]) -> dict[int, list[str]]:
    """Меняет ключи и значения местами, сохраняя дубликаты в списках."""
    return {
        value: [key for key, current in data.items() if current == value]
        for value in sorted(set(data.values()))
    }

original: dict[str, int] = {"a": 1, "b": 2, "c": 1, "d": 3, "e": 2}
inverted = invert_dict(original)

print(f"{'Исходный словарь:':<26} {original}")
print(f"{'Инвертированный словарь:':<26} {inverted}")
print("\nКлючи с одинаковыми значениями объединены в списки.")
