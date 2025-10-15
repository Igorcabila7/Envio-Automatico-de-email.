# campanhas/forms.py

from django import forms
from .models import Contato 

class DisparoManualForm(forms.Form):
    contato = forms.ModelChoiceField(
        queryset=Contato.objects.filter(ativo=True).order_by('nome'),
        label="Selecione o Contato Destino",
        empty_label="--- Selecione um Contato ---",
        required=True, # Garanta que a vírgula do erro anterior está aqui!
    )
    
    assunto = forms.CharField(max_length=255, label="Assunto do E-mail")
    
    # CORREÇÃO AQUI: Garanta que está escrito 'Textarea'
    corpo_mensagem = forms.CharField(widget=forms.Textarea, label="Corpo da Mensagem")