from django.http import HttpResponse


# Create your views here.
def download(request, nome, exp):
    return HttpResponse(f" Baixando: {nome}.{exp}")