import requests

URL= 'https://api.pokemonbattle.ru/v2'
TOKEN= 'adc23835b13014ddb071ec0e2e039cc3'
HEADER = {'Content-type':'application/json','trainer_token':TOKEN}
BODY_CREATE= {
    "name": "generate",
    "photo_id": -1
}
BODY_CHANGE_NAME = {
    "pokemon_id": "532260" ,
    "name": "wwww"
}
BODY_ADD_POKEBALL = {"pokemon_id" : "532260" }


'''response = requests.post(url = f'{URL}/pokemons', headers=HEADER, json=BODY_CREATE)
print(response.text)'''

'''response_change_name = requests.patch(url=f'{URL}/pokemons' , headers=HEADER , json=BODY_CHANGE_NAME)
print(response_change_name.text)'''

respone_add_pokeball = requests.post(url= f'{URL}/trainers/add_pokeball' , headers=HEADER , json=BODY_ADD_POKEBALL , )
print(respone_add_pokeball.text)
