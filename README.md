# ue19-lab-05 - Blague aleatoire

Petit programme Python 3 qui interroge l'API publique [JokeAPI](https://v2.jokeapi.dev/) avec la librairie
`requests` et affiche une blague en francais.

## Fonctionnalites

- Recupere une blague au hasard (toutes categories, mode "safe" : pas de blague offensante).
- Gere les deux formats de JokeAPI : blague en une ligne, ou question puis reponse.
- Affiche un message clair si l'API ne repond pas (pas de connexion, erreur serveur, delai de 10 s depasse).
- Aucune cle d'API n'est necessaire.

## Fichiers

- `app.py` : le programme qui interroge l'API.
- `requirements.txt` : les dependances (requests).
- `Dockerfile` : construit l'image du conteneur qui execute `app.py`.

## Lancer avec Python

Prerequis : Python 3.

```bash
git clone https://github.com/Louys-Jayson/ue19-lab-05.git
cd ue19-lab-05
pip install -r requirements.txt
python app.py
```

## Lancer avec Docker

Prerequis : Docker.

```bash
docker build -t ue19-lab-05 .
docker run --rm ue19-lab-05
```

Le conteneur affiche une blague puis s'arrete (`--rm` le supprime ensuite).

## Exemple de sortie

```
Categorie : Misc
Qu'est-ce qu'un Canif?
C'est un p'tit fien.
```
