from django.urls import path
from . import views

urlpatterns = [
    path('', views.catalogo, name='catalogo'),
    path('nuevo/', views.nuevo_producto, name='nuevo_producto'),
    path('clientes/', views.clientes, name='clientes'),
]