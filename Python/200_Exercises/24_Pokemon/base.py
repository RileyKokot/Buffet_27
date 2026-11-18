import requests

print("What Pokemon would you like to learn about?")
poke = input().lower()

url = "https://pokeapi.co/api/v2/pokemon/" + poke
pokemon = requests.get(url).json()

# 5 Fun Facts
print("1. Type:", pokemon["types"][0]["type"]["name"])
print("2. Ability:", pokemon["abilities"][0]["ability"]["name"])
print("3. Pokedex Number:", pokemon["id"])
print("4. Height:", pokemon["height"])
print("5. Weight:", pokemon["weight"])



# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer
