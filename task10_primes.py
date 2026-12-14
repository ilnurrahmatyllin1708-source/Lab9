from collections.abc import Iterator

def primes() -> Iterator[int]:
    """Бесконечно выдаёт простые числа."""
    number = 2
    while True:
        is_prime = True
        divisor = 2
        while divisor * divisor <= number:
            if number % divisor == 0:
                is_prime = False
                break
            divisor += 1
        if is_prime:
            yield number
        number += 1

generator = primes()

print("Первые 20 простых чисел:")
for _ in range(20):
    print(next(generator), end=" ")
print()
