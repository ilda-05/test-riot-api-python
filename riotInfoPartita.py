import requests 
import api_key

API = api_key.API_KEY

richiesta = requests.get("https://europe.api.riotgames.com/lol/match/v5/matches/EUW1_7552928364?api_key="+API)

contenuto = richiesta.json()

info_partita=contenuto["info"]

print("--- Modalità ---")

print(info_partita["gameMode"])

print("--- Giocatori ---")

# Soluzione più lenta e inutile, non serve mandare una richiesta get per trovare il nome e tag di ogni giocatore,
# tutte le informazioni sono già disponibili 
'''
for item in info_partita["participants"]:
    contenuto = requests.get("https://europe.api.riotgames.com/riot/account/v1/accounts/by-puuid/"+item["puuid"]+"?api_key=" + API).json()
    
    print(contenuto["gameName"]+"#"+contenuto["tagLine"]+ " || TEAM : " + ("Blue" if item["teamId"] == 100 else "Red") )
    print("KILLS :",item["kills"])
    print("DEATHS :",item["deaths"])
    print("ASSISTS :",item["assists"])
    print("----")
'''  

# Soluzione più veloce, prende nome e tag di tutti i giocatori facendo una sola richiesta
for item in info_partita["participants"]:
    
    print(item["riotIdGameName"]+"#"+item["riotIdTagline"]+ " || TEAM : " + ("Blue" if item["teamId"] == 100 else "Red") )
    print("KILLS :",item["kills"])
    print("DEATHS :",item["deaths"])
    print("ASSISTS :",item["assists"])
    print("----")
    
for item in info_partita["teams"]:
    if item["win"] == True:
        print("Winner team : " + ("Blue" if item["teamId"] == 100 else "Red"))
    