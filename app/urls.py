from django.urls import path
from app import views

urlpatterns = [
    path('saudacao/<str:name>/', views.saudacao,  name='saudacao'),
]
