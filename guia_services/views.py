from rest_framework import viewsets
from guia_services.serializer import *
from guia_services.models import *
from django.http import JsonResponse
from bs4 import BeautifulSoup
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from rest_framework.pagination import PageNumberPagination

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100000

class SurnameViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Apelidos"""
    queryset = Surname.objects.all()
    serializer_class = SurnameSerializer
    pagination_class = StandardResultsSetPagination

class BussViewSet(viewsets.ModelViewSet):
    """Exibindo todos os Hoários de Onibus"""
    queryset = Buss.objects.all()
    serializer_class = BussSerializer

def trata_html(input):
    return " ".join(input.split()).replace('> <', '><')

def weather(request):
    url = 'https://www.climatempo.com.br/previsao-do-tempo/cidade/511/pilardosul-sp'
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/76.0.3809.100 Safari/537.36'}
    response = {}
    try:
        req = Request(url, headers = headers)
        response = urlopen(req)
        html = response.read().decode('utf-8')
        html = trata_html(str(html))
        soup = BeautifulSoup(html, 'html.parser')
        temp_max = soup.find("span",  {"id": "max-temp-1"}).getText().split('\u00b0')[0]
        temp_min = soup.find("span",  {"id": "min-temp-1"}).getText().split('\u00b0')[0]
        response = {"min": temp_min, "max": temp_max}
        print(f"Temepratura Miníma para Hoje em Pilar do Sul é de {temp_min}ºC, e a Máxima é de {temp_max}ºC. (Fonte: Clima Tempo)")
        
    except HTTPError as e:
        print(e.status, e.reason)
        
    except URLError as e:
        print(e.reason)

    return JsonResponse(response, status=200)