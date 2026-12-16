import requests


def get_text():
    url="https://example.com"
    #headers={}
    response = requests.get(url)
    return response.text
