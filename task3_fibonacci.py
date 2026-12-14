from collections.abc import Iterator

def fibonacci() -> Iterator[int]:
    """Бесконечно выдаёт числа Фибоначчи."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

generator = fibonacci()

print("Первые 10 чисел Фибоначчи:")
for _ in range(10):
    print(next(generator), end=" ")
print()
