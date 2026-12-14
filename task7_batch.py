from collections.abc import Iterable, Iterator

def batch_generator(iterable: Iterable[int], size: int) -> Iterator[list[int]]:
    """Лениво разбивает последовательность на подсписки."""
    batch: list[int] = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch

numbers: list[int] = list(range(1, 9))
print(f"Исходный список: {numbers}")
print("Пакеты по 3 элемента:")

for index, batch in enumerate(batch_generator(numbers, 3), start=1):
    print(f"Пакет {index}: {batch} (элементов: {len(batch)})")
