from django.db import models

# Create your models here.
class Contato(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefone =  models.CharField(max_length=20,blank=True,null=True)
    inscrito_em = models.DateTimeField(auto_now_add=True)
    ativo = models.BooleanField(default=True)
    
    def __str__(self):
        return self.email
    
class Template(models.Model):
    nome = models.CharField(max_length=100)
    assunto = models.CharField(max_length=200)
    corpo_email = models.TextField()
    
    def __str__(self):
        return self.nome
class HistoricoDisparo(models.Model):
     contato = models.ForeignKey(
         Contato,
         on_delete=models.SET_NULL,
         null=True,
         blank=True
     )
     assunto = models.CharField(max_length=255)
     data_disparo = models.DateTimeField(auto_now_add=True) #Data em que o disparo foi feito
     
     #Campo para registrar o status final da tarefa Celery
     
     STATUS_CHOICES =[
        ('SOCCESS','Socesso'),
        ('FAITURE','Falha'),
        ('PENDING','Pendente/Em Fila'),#Util se registrar antes de executar
     ]
     
     status = models.CharField(
         max_length=10,
         choices=STATUS_CHOICES,
         default='PENDING'
     )
     
     mensagem_erro = models.TextField(null=True,blank=True)
     task_id = models.CharField(max_length=50,unique=True)
     
     
