ips: list[str] = [
    "192.168.1.10",
    "10.0.0.5",
    "192.168.1.10",
    "172.16.0.3",
    "10.0.0.5",
    "192.168.1.20",
    "172.16.0.3",
    "10.0.0.7",
    "192.168.1.10",
]

unique_ips: set[str] = set(ips)
sorted_ips: list[str] = sorted(unique_ips)

print(f"Всего адресов в списке: {len(ips)}")
print(f"Уникальных адресов: {len(unique_ips)}")
print(f"Удалено дубликатов: {len(ips) - len(unique_ips)}")
print("\nУникальные IP по возрастанию:")
for ip in sorted_ips:
    print(ip)
