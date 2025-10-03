import requests 
import api_key

API = api_key.API_KEY

NAME="Sung_Jin_woo"

TAG="SOUL"

request = requests.get("https://europe.api.riotgames.com/riot/account/v1/accounts/by-riot-id/"+NAME+"/"+TAG+"?api_key=" + API)

info_giocatore = request.json()

print(info_giocatore)

request = requests.get("https://europe.api.riotgames.com/lol/match/v5/matches/by-puuid/"+info_giocatore["puuid"]+"/ids?start=0&count=10&api_key=" + API)

id_partite = request.json()

print(id_partite)

partita=input("scegli l'id della partità per vedere i giocatori")

request = requests.get("https://europe.api.riotgames.com/lol/match/v5/matches/"+partita+"?api_key=" + API)

info_partita=request.json()

print("Giocatori in partita con id : " + info_partita["metadata"]["matchId"])

for player_puuid in info_partita["metadata"]["participants"]:
    contenuto = requests.get("https://europe.api.riotgames.com/riot/account/v1/accounts/by-puuid/"+player_puuid+"?api_key=" + API).json()
    
    print(contenuto["gameName"]+"#"+contenuto["tagLine"])

