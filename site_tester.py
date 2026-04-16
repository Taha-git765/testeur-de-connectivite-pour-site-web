import requests
import time

sites = [
    "https://mandicouba.net/",
    "https://govathon.sn/actualites/",
    "https://www.yelloapp.co/",
    "https://httpbin.org/status/404"
]

print("Verification de la disponibilite des sites...")

for url in sites:
    print("-------------------------------------------------------------------------------------")
    try:
        debut = time.time()

        response = requests.get(url, timeout=5)

        # Leve automatiquement une exception de type requests.exceptions.HTTPError
        # en cas d'erreur
        response.raise_for_status()

        temps_reponse = time.time() - debut

        code = response.status_code

        if 200 <= code < 300:
            etat = "UP"
        else:
            etat = "DOWN"
        
        print (f"{url} - etat: {etat} - code: {code} - temps de reponse: {temps_reponse:.2f}")

    except Exception as e:
        print(f"{url} - DOWN ({e})") # les requests.exceptions.HTTPError sont inclues ici
    except requests.exceptions.Timeout as e:
        print(f"{url} - DOWN (delai d'attente depasse)")
    except requests.exceptions.ConnectionError as e:
        print(f"{url} - DOWN (connexion impossible)")

print("-------------------------------------------------------------------------------------")
print("Fin des verifications...")