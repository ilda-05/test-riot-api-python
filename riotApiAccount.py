import requests
import api_key

API = api_key.API_KEY

richiesta = requests.get("https://europe.api.riotgames.com/riot/account/v1/accounts/by-riot-id/Sung_Jin_woo/SOUL?api_key=" + API)

contenuto = richiesta.json()

print(contenuto)