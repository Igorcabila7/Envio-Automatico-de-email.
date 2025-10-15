# Envio-Automatico-de-email.
O projecto esta na branch master


📧Projeto de Automação de E-mail Assíncrono com Django e Celery
Este projeto é uma aplicação Django construída para demonstrar e gerenciar o envio de e-mails em massa de forma assíncrona. Ele utiliza o Celery como task queue e Redis rodando apartir do wsl2 do ubuntu como broker para desacoplar tarefas demoradas do processo principal da aplicação web, garantindo alto desempenho e escalabilidade.

✨ Funcionalidades Principais
Processamento Assíncrono: Uso de Celery para gerenciar tarefas de envio de e-mail em segundo plano, evitando travamento da interface do usuário.

Agendamento de E-mail (Celery Beat): Capacidade de configurar e agendar o envio de e-mails periodicamente (ex: a cada minuto, dia, etc.).

Interface de Disparo Manual: Área administrativa ou view dedicada para selecionar contatos dinamicamente e disparar campanhas de e-mail sob demanda.

Templates em HTML: Utilização de EmailMultiAlternatives e templates Django para enviar e-mails ricos e formatados em HTML.

Log de Histórico (Auditoria): Modelo de banco de dados (HistoricoDisparo) para rastrear o status de cada envio de e-mail (PENDING, SUCCESS, FAILURE), fornecendo auditoria completa das campanhas.

💻 Tecnologias Utilizadas
Backend: Python, Django

Fila de Tarefas (Task Queue): Celery

Broker/Backend de Resultados: Redis

Banco de Dados: SQLite (pode ser migrado para PostgreSQL/MySQL em produção)

Monitoramento: Flower (monitoramento de tarefas Celery)
