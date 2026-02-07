from .views import generate_reponse, generate_image

from django.urls import path

urlpatterns = [
    path('generate/', generate_reponse, name='generate_reponse'),
    path('image/', generate_image, name="image")
]