'''
1. Consumir una Api para extraer información 
2. Almacenar la información en un json. Si no posee demasiada información, 
    accedan a los id 1x1 y armar un nuevo json con la información de c/u.
3. Armar un Csv con almenos 4 campos de la información. Ej: id,nombre,pais, descripción
'''
import requests;
import json;
import csv;

api_base = "https://api.attackontitanapi.com"
resource_endpoint = "titans"
full_url = f"{api_base}/{resource_endpoint}"

# PUNTO 1
def get_api_resource(url):
    response = requests.get(url)
    data = response.json()
    return data["results"]

# print(get_api_resource(full_url))

# PUNTO 2
def create_titans_json():
    titans_data = get_api_resource(full_url)

    with open("titans.json", "w", encoding="utf-8") as f:
        json.dump(titans_data, f, indent = 4)

# create_titans_json()

# PUNTO 3

def create_titans_csv():
    titans_data = get_api_resource(full_url)
    columns_filtered = ["id", "name", "height", "allegiance", "abilities"]
    titans_data_filtered= []

    for titan in titans_data:
        titan_filtered = {k:v for k,v in titan.items() if k in columns_filtered}
        titans_data_filtered.append(titan_filtered)

    with open ("titans_csv", "w", encoding = "utf-8", newline = "") as f:
        writer = csv.DictWriter(f, fieldnames = columns_filtered)
        writer.writeheader()
        writer.writerows(titans_data_filtered)
    return

create_titans_csv()
