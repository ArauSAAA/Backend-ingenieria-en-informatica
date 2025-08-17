from django.urls import path
from . import views

urlpatterns = [
    path('index/<str:nombre>/<str:apellido>/', views.index),
    path('contacto/', views.contacto),
    path('edadFutura/<str:miEdad>/<str:anioFuturo>/', views.edadFutura),
]