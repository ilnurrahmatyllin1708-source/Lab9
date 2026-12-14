import re
from pathlib import Path

def analyze_logs(log_path: Path) -> tuple[set[str], dict[str, int], int, int]:
    """Извлекает IP-адреса и считает успешные запросы из файла логов."""
    pattern = re.compile(r"^\[([\d.]+)\] \[(\d{3})\](?: .*)?$")
    unique_ips: set[str] = set()
    ok_counts: dict[str, int] = {}
    total = 0
    skipped = 0
    with open(log_path, encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            if not line:
                continue
            total += 1
            match = pattern.match(line)
            if not match:
                skipped += 1
                continue
            ip, status = match.groups()
            unique_ips.add(ip)
            if status == "200":
                ok_counts[ip] = ok_counts.get(ip, 0) + 1
    return unique_ips, ok_counts, total, skipped

log_path = Path(__file__).parent / "logs.txt"
unique_ips, ok_counts, total, skipped = analyze_logs(log_path)

print(f"Файл: {log_path.name}")
print(f"Всего строк: {total}")
print(f"Корректных строк: {total - skipped}")
print(f"Пропущено некорректных строк: {skipped}")
print(f"Уникальных IP: {len(unique_ips)}")

print("\nУникальные IP-адреса:")
for ip in sorted(unique_ips):
    print(ip)

print("\nКоличество запросов со статусом 200:")
for ip in sorted(unique_ips):
    print(f"{ip:<16} {ok_counts.get(ip, 0)}")
