from django.contrib import admin
from .models import Contato,Template,HistoricoDisparo
from .tasks import enviar_email_contato

# Register your models here.


class ContatoAdmin(admin.ModelAdmin):
    list_display =('nome','email','inscrito_em','ativo')
    search_fields = ('nome','email')
    list_filter = ('ativo','inscrito_em')
    # Adicione a acao que dispara o Celery Worker
    # Actions = [enviar_email_contato]
    # Se voce ainda nao criou a acao Celery,comece simples:
    pass

@admin.register(HistoricoDisparo)
class HistoricoDisparoAdmin(admin.ModelAdmin):
    list_display = ('assunto', 'contato', 'data_disparo', 'status', 'task_id')
    list_filter = ('status', 'data_disparo')
    search_fields = ('assunto', 'contato__nome', 'contato__email', 'task_id')
    
    readonly_fields = ('data_disparo', 'task_id', 'contato') # Não podem ser alterados pelo Admin

admin.site.register(Contato,ContatoAdmin)
admin.site.register(Template)

    




