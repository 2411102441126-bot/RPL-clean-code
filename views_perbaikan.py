import requests 
from django.shortcuts import render 
from django.http import HttpRequest 
 
DICTIONARY_API_BASE_URL = "https://api.dictionaryapi.dev/api/v2/entries/en" 
DEFAULT_WORD = "hello" 
 
def fetch_word_definition(word: str): 
    url = f"{DICTIONARY_API_BASE_URL}/{word}" 
    try: 
        response = requests.get(url, timeout=5) 
        response.raise_for_status() 
        api_result = response.json() 
        return api_result[0] if api_result else None 
    except: 
        return None 
 
def kamus_view(request: HttpRequest): 
    definition_data = fetch_word_definition(DEFAULT_WORD) 
    context = { 
        "title": f"Hasil API Kamus: {DEFAULT_WORD}", 
        "data": definition_data, 
        "word": DEFAULT_WORD, 
    } 
    return render(request, "kamus.html", context) 
