from .views import generate_reponse

from django.urls import path

urlpatterns = [
    path('generate/', generate_reponse, name='generate_reponse'),
]