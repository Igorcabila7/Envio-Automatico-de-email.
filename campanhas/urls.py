from django.urls import path
from . import views

urlpatterns =[
    path('disparar/',views.disparar_email_manual, name='pagina_disparo'),
]