import sys

import requests

API_URL = "https://v2.jokeapi.dev/joke/Any"
PARAMS = {"lang": "fr", "safe-mode": ""}


def get_joke():
    response = requests.get(API_URL, params=PARAMS, timeout=10)
    response.raise_for_status()
    data = response.json()
    if data.get("error"):
        raise ValueError(data.get("message", "Erreur inconnue de l'API"))
    return data


def format_joke(data):
    if data["type"] == "single":
        return data["joke"]
    return data["setup"] + "\n" + data["delivery"]


def main():
    try:
        joke = get_joke()
    except (requests.RequestException, ValueError) as e:
        print("Impossible de recuperer une blague :", e)
        return 1
    print("Categorie :", joke["category"])
    print(format_joke(joke))
    return 0


if __name__ == "__main__":
    sys.exit(main())
