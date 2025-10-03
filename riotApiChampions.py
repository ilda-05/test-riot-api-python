import requests

richiesta = requests.get("https://ddragon.leagueoflegends.com/cdn/15.19.1/data/en_US/champion.json")

contenuto = richiesta.json() 

for champ_name,champ_info in contenuto["data"].items():
    print(champ_name,champ_info["key"])
