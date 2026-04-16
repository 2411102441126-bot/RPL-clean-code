import requests 
from django.shortcuts import render 
 
def kamus(request): 
    url = "https://api.dictionaryapi.dev/api/v2/entries/en/hello" 
    response = requests.get(url) 
 
    if response.status_code == 200: 
        data_api = response.json()[0] 
    else: 
        data_api = None 
 
    context = { 
        "title": "Hasil API Kamus", 
        "data": data_api, 
    } 
    return render(request, "kamus.html", context) 
