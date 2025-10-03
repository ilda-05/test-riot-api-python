import requests
import api_key

campioni_id = dict()

API = api_key.API_KEY

richiesta = requests.get("https://euw1.api.riotgames.com/lol/platform/v3/champion-rotations?api_key=" + API)

rotazioneCampioniGratuiti = richiesta.json()

richiesta = requests.get("https://ddragon.leagueoflegends.com/cdn/15.19.1/data/en_US/champion.json")

infoCampioni = richiesta.json() 

for campione, id_campione in infoCampioni["data"].items() :
    campioni_id[id_campione["key"]]=campione

print("Campioni gratuiti")
print("-----------------")

for campione in rotazioneCampioniGratuiti["freeChampionIds"] :
    print(campioni_id[str(campione)])
    
print("Campioni gratuiti per i giocatori fino al livello",rotazioneCampioniGratuiti["maxNewPlayerLevel"])
print("-----------------")

for campione in rotazioneCampioniGratuiti["freeChampionIdsForNewPlayers"] :
    print(campioni_id[str(campione)])
    

    



