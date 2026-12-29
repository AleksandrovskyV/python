import json, time, requests

hardset_url  = 1   # 0,1,2 жёсткое указание
ctimeout = 90  # время на запрос
urls =[ # api/interpreter - прямой к серверу
"https://maps.mail.ru/osm/tools/overpass",
"https://overpass.private.coffee",
"https://overpass-api.de",
]

# see bbox
#https://overpass-turbo.eu/?&C=59.90168;30.33222;11
# russia mirror not work
#https://maps.mail.ru/osm/tools/overpass/?&C=59.90168;30.33222;11

target = "subway"
bbox = "29.8,59.7,30.7,60.2"
query = f"""
[out:json][timeout:{ctimeout}];
node["station"="subway"](59.7,29.8,60.2,30.7);
out body;
"""

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json"
}

best_url = None
if hardset_url is not None:
    best_url = urls[hardset_url]
    print(f"hard set link: {best_url}")
else:
    print("checking servers Overpass API...")
    best_time = float("inf")
    ping_payload = {"data": "[out:json];node(1);out;"}

    for url in urls:
        try:
            start = time.time()
            res = requests.get(url, params=ping_payload, headers=headers, timeout=5)
            duration = time.time() - start

            if res.status_code in (200, 400):
                print(f"-> {url} | {duration:.2f} сек")
                if duration < best_time:
                    best_time = duration
                    best_url = url
            else:
                print(f"-> {url} | Error {res.status_code}")
        except requests.RequestException:
            print(f"-> {url} | No Answer")

if not best_url:
    print("\nError: Failed search best url")
    exit()


target_url = best_url + "/api/interpreter"
payload = {"data": query}
print(f"send request to ({target_url})...")
try:
    response = requests.get(target_url, params=payload, headers=headers, timeout=ctimeout+10)
    response.raise_for_status()  
    
    try:
        data = response.json()
    except json.JSONDecodeError:
        print("\n Error: server return html")
        exit()

    output_filename = f"op_{target}.json"
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        
    print(f"\nSucces! File: {output_filename}")

except requests.exceptions.RequestException as e:
    print(f"\nError: {e}")