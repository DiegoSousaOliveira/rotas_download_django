from django.http import HttpResponse


# Create your views here.
def perfil(request, nome=None):
    if not(nome):
        return HttpResponse("Perfil de visitante")
    
    return HttpResponse(f"Perfil de {nome}")