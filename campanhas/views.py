# campanhas/views.py

from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib import messages
from .tasks import enviar_email_contato
from .forms import DisparoManualForm 

def disparar_email_manual(request):
    if request.method == 'POST':
        form = DisparoManualForm(request.POST)
        
        if form.is_valid():
            contato_obj = form.cleaned_data['contato'] 
            assunto = form.cleaned_data['assunto']
            corpo_mensagem = form.cleaned_data['corpo_mensagem']
            
            contato_id = contato_obj.id
            
            enviar_email_contato.delay(contato_id, assunto, corpo_mensagem)
            
            messages.success(request, f'Tarefa disparada para "{contato_obj.nome}". Assunto: "{assunto}"')
            return redirect('pagina_disparo')
        # SE O FORMULÁRIO FOR INVÁLIDO, APENAS DEIXE O CÓDIGO CAIR PARA O RETORNO FINAL
        # Ele só passa por aqui se o if form.is_valid() for FALSO
        else:
            messages.error(request, 'Erro de validação: Por favor, verifique os campos do formulário.')

    else:
        # GET request: cria um formulário vazio
        form = DisparoManualForm()

    # ESTE RETURN DEVE SER O ÚNICO RESPONSÁVEL POR RENDERIZAR A PÁGINA (GET ou POST inválido)
    return render(request, 'campanhas/disparar_email.html', {'form': form})