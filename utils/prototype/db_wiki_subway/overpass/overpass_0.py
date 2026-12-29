import json
import requests

# Твой запрос: ищем аэродромы по всей геометрии России
query = """
[out:json][timeout:180];
area["ISO3166-1"="RU"]->.russia;
(
  nwr["aeroway"="aerodrome"]["icao"](area.russia);
  nwr["aeroway"="aerodrome"]["iata"](area.russia);
);
out geom tags;
"""

# ИСПОЛЬЗУЕМ ГЛОБАЛЬНЫЙ СЕРВЕР PRIVATE.COFFEE (БЫВШИЙ KUMI SYSTEMS)
url = "https://overpass.private.coffee/api/interpreter"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json",
    "Referer": "https://overpass.private.coffee/"
}

print("Отправка запроса к глобальному Overpass API (private.coffee)...")
print("Запрос тяжелый (вся Россия), ожидание ответа может занять до 30-40 секунд.")

try:
    # Отправляем POST запрос
    response = requests.post(url, data={"data": query}, headers=headers, timeout=200)
    response.raise_for_status()  
    
    # Проверяем структуру ответа перед парсингом
    try:
        data = response.json()
    except json.JSONDecodeError:
        print("\n❌ Ошибка: Сервер снова вернул текст вместо JSON. Вот начало ответа:")
        print(response.text[:400])
        exit()
        
    output_filename = "russia_airports.json"
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        
    print(f"\n🎉 Успешно! Данные сохранены на ПК в файл: {output_filename}")
    print(f"Всего объектов найдено: {len(data.get('elements', []))}")

except requests.exceptions.RequestException as e:
    print(f"\n❌ Ошибка сети или сервера: {e}")
