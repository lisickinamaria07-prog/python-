# Функция для сортировки по количеству
def get_count(pair):
    return pair[1]


# Создание словарей
ip_counts = {}
status_counts = {}
path_counts = {}

# Общие счётчики
total_requests = 0
total_bytes = 0

# Чтение файла
with open("logs.txt", "r", encoding="utf-8") as file:

    for line in file:

        line = line.strip()

        if line == "":
            continue

        # Разделение строки по кавычкам
        parts = line.split('"')

        # Получение IP-адреса
        ip = parts[0].split()[0]

        # Получение пути запроса
        path = parts[1].split()[1]

        # Получение статуса и размера ответа
        tail = parts[2].split()

        status = tail[0]
        size = int(tail[1])

        # Подсчёт IP-адресов
        ip_counts[ip] = ip_counts.get(ip, 0) + 1

        # Подсчёт статус-кодов
        status_counts[status] = status_counts.get(status, 0) + 1

        # Подсчёт путей
        path_counts[path] = path_counts.get(path, 0) + 1

        # Подсчёт запросов и байтов
        total_requests += 1
        total_bytes += size


# Сортировка по убыванию количества запросов

ip_top = sorted(ip_counts.items(), key=get_count, reverse=True)

status_top = sorted(status_counts.items(), key=get_count, reverse=True)

path_top = sorted(path_counts.items(), key=get_count, reverse=True)


# Топ-5 IP-адресов

print("Топ-5 IP-адресов:")

for ip, count in ip_top[:5]:
    percent = count / total_requests * 100
    print(f"{ip} - {count} запросов ({percent:.1f}%)")


# Статус-коды

print("\nСтатус-коды:")

for status, count in status_top:
    percent = count / total_requests * 100
    print(f"{status} - {count} запросов ({percent:.1f}%)")


# Топ-3 популярных путей

print("\nСамые популярные пути:")

for path, count in path_top[:3]:
    print(path, "-", count, "запросов")


# Общий размер ответов

print("\nОбщий размер ответа:", total_bytes, "байт")
