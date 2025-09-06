import requests

API_URL = "https://api.thecatapi.com/v1/breeds/search"


def validate_breed(breed_name: str) -> bool:
    response = requests.get(API_URL, params={"q": breed_name})
    if response.status_code == 200:
        data = response.json()
        return len(data) > 0
    return False
