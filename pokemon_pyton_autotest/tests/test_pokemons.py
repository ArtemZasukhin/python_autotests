import requests
import pytest


URL= 'https://api.pokemonbattle.ru/v2'
TOKEN = 'adc23835b13014ddb071ec0e2e039cc3'
HEADER = {'Content-type':'application/json','trainer_token': TOKEN}
TRAINER_id = "42781"
BODY_CREATE= {
    "name": "generate",
    "photo_id": -1
}

def test_trainer_code():
    response = requests.get(url = f'{URL}/trainers',headers=HEADER , params={"trainer_id" :TRAINER_id }) 
    assert response.status_code == 200
    

def test_trainer_id():
    response_id = requests.get(url = f'{URL}/trainers',headers=HEADER , params={"trainer_id" :TRAINER_id }) 
    assert response_id.json()["data"][0]["id"]== "42781"