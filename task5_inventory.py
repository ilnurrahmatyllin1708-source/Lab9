def add_item(inventory: dict[str, int], name: str, quantity: int) -> None:
    """Добавляет товар или увеличивает его количество."""
    if quantity <= 0:
        raise ValueError("Количество должно быть положительным")
    inventory[name] = inventory.get(name, 0) + quantity

def remove_item(inventory: dict[str, int], name: str, quantity: int) -> None:
    """Удаляет товар или уменьшает его количество."""
    if name not in inventory:
        raise ValueError("Товара нет на складе")
    if quantity <= 0:
        raise ValueError("Количество должно быть положительным")
    if quantity > inventory[name]:
        raise ValueError("Недостаточно товара на складе")
    inventory[name] -= quantity
    if inventory[name] == 0:
        del inventory[name]

def update_item(inventory: dict[str, int], name: str, quantity: int) -> None:
    """Устанавливает новое количество товара."""
    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")
    if quantity == 0:
        inventory.pop(name, None)
    else:
        inventory[name] = quantity

inventory: dict[str, int] = {"яблоки": 10, "бананы": 5}
print(f"Начальный инвентарь: {inventory}")

add_item(inventory, "яблоки", 4)
add_item(inventory, "груши", 7)
remove_item(inventory, "бананы", 2)
update_item(inventory, "груши", 12)
update_item(inventory, "яблоки", 8)
print(f"После операций:      {inventory}")

print("\nПроверка ошибок:")
try:
    remove_item(inventory, "бананы", 100)
except ValueError as error:
    print(f"Ошибка: {error}")

try:
    add_item(inventory, "сливы", -1)
except ValueError as error:
    print(f"Ошибка: {error}")
