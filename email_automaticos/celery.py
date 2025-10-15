import os
from celery import Celery

#Define as configuracoes padrao do Django para o Celery
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'email_automaticos.settings')

#Cria a instancia da aplicacao Celery
# O nome do CereryApp e baseado no seu projecto

app = Celery('email_automaticos')

#Carrega as configuracoes de settings.py (Prefixo CELERY)
app.config_from_object('django.conf:settings', namespace = 'CELERY') 

#Descobre automaticamente as tasks nos seus apps registrados (como ampanhas)
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f"Request: {self.request!r}")