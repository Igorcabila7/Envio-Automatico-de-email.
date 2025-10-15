# campanhas/tasks.py

from celery import shared_task
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string 
from django.conf import settings
from django.db import transaction, connection # NOVO: Importe o gerenciador de transações

@shared_task(bind=True) 
def enviar_email_contato(self, contato_id, assunto, corpo_mensagem):
    print("WORKER ESTÁ EXECUTANDO O CÓDIGO MAIS RECENTE!") # Linha de diagnóstico
    raise Exception("Erro forçado para diagnóstico!")
    # Importação atrasada (manter para garantir o carregamento do modelo)
    from campanhas.models import Contato, HistoricoDisparo 
    
    # Tenta obter o contato
    try:
        contato = Contato.objects.get(pk=contato_id)
        email_destino = contato.email
    except Contato.DoesNotExist:
        return f"Falha: Contato com ID {contato_id} não encontrado." 
    
    
    # 1. CRIAMOS O REGISTRO DENTRO DE UM BLOCO TRANSACTION.ATOMIC
    # Isso garante que a criação do registro seja atômica.
    try:
        with transaction.atomic():
            historico = HistoricoDisparo.objects.create( 
                contato=contato,
                assunto=assunto,
                status='PENDING', 
                task_id=self.request.id 
            )
            
            # --- Lógica de Envio ---
            contexto = {
                'assunto': assunto,
                'corpo_mensagem': corpo_mensagem,
                'nome': contato.nome,
            }
            html_content = render_to_string('email_templates/email_padrao.html', contexto)
            text_content = corpo_mensagem
            
            email = EmailMultiAlternatives(
                subject=assunto,
                body=text_content,
                to=[email_destino]
            )
            email.attach_alternative(html_content, "text/html")
            email.send(fail_silently=False) # Lembre-se, se o SMTP não estiver configurado, ele irá para o console.
            
            # 2. ATUALIZAR O LOG
            historico.status = 'SUCCESS'
            historico.save() # O commit final acontece ao sair do bloco 'with transaction.atomic():'
            if connection.in_atomic_block:
                pass # Se estiver em atomic, ele comita na saída
            else:
                connection.commit()
        print(f"E-mail HTML disparado e Log registrado para {contato.nome} via Celery.")
        return f"E-mail enviado com sucesso para Contato ID {contato_id}"

    except Exception as e:
        # 3. TRATAMENTO DE FALHA
        # Usamos o ID da tarefa para encontrar o registro (se ele foi criado)
        try:
            historico = HistoricoDisparo.objects.get(task_id=self.request.id)
            historico.status = 'FAILURE'
            historico.mensagem_erro = str(e)
            historico.save()
        except HistoricoDisparo.DoesNotExist:
            pass # Se não foi possível criar o registro inicial, apenas ignoramos.

        print(f"Erro no envio para {contato.nome}: {e}")
        raise # Lança a exceção de volta para o Celery