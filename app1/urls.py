from django.urls import path
from . import views

urlpatterns = [
    path('perfil/', views.perfil, name='perfil'),
    path('perfil/<str:nome>/', views.perfil, name='perfil_nomeado')
]
