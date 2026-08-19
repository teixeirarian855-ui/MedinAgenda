# 📅 MedinAgenda

Sistema desenvolvido em Python para automatizar o processamento de informações de agendamentos e facilitar a criação de eventos no Google Calendar.

## 💡 Sobre o projeto

O MedinAgenda foi desenvolvido com o objetivo de transformar mensagens de agendamento em dados estruturados, reduzindo a necessidade de cadastrar manualmente cada consulta no calendário.

A aplicação recebe uma mensagem contendo informações do agendamento, identifica os principais dados e utiliza a API do Google Calendar para criar o evento automaticamente.

## 🚀 Funcionalidades

- 📋 Leitura de mensagens de agendamento
- 🔎 Extração automática dos dados do paciente
- 🏥 Identificação do convênio
- 📅 Identificação de data e horário
- 🖥️ Interface gráfica para processamento dos agendamentos
- 📆 Integração com Google Calendar
- 🔐 Autenticação utilizando a API do Google
- 🛡️ Proteção das credenciais através do `.gitignore`

## 🛠️ Tecnologias utilizadas

- Python
- CustomTkinter
- Google Calendar API
- Google API Client
- Google Auth
- Git
- GitHub

## 📂 Estrutura do projeto

```text
MedinAgenda/
│
├── agenda.py
├── google_agenda.py
├── interface.py
├── main.py
├── parser.py
├── requirements.txt
├── README.md
└── .gitignore