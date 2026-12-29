# pip install overpass
import overpass, json

myUserAgent = "OSM Subway (v.aleksandrovsky@gmail.com)"

# other enpoints (private need ~over 90 timeout)
# https://maps.mail.ru/osm/tools/overpass/api/interpreter
# https://overpass.private.coffee/api/interpreter
myEndPoint  = "https://maps.mail.ru/osm/tools/overpass/api/interpreter"

# delete endpoint > classic ".de"
api = overpass.API(user_agent=myUserAgent, timeout=20)

target_name = "subway"
lat, lon = 55.751244, 37.618423  # Москва
radius_meters = 20000   # 20 km (~zoom 11)

query = f"""
nwr["station"="subway"](around:{radius_meters},{lat},{lon}); out center;
"""

response = api.get(query,responseformat="json",)

print(f"\n\nFind: {len(response['elements'])}")

output_filename = f"op_{target_name}_mpsw.json"

with open(output_filename, "w", encoding="utf-8") as f:
    json.dump(response, f, ensure_ascii=False, indent=2)

print(f"\nSuccess! File: {output_filename}")