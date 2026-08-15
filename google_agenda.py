from __future__ import print_function

from  datetime import datetime, timedelta

from parser import extrair_dados

import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar"]


def conectar_google_agenda():

    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build(
        "calendar",
        "v3",
        credentials=creds
    )

    return service

def converter_data_hora(data, horario): 
    data_hora = datetime.strptime(
        f"{data} {horario}",
        "%d/%m/%Y %Hh%M"   
    )
    return data_hora

def criar_evento(service, dados, data_hora):

    evento = {
        "summary": f"Consulta - {dados['nome']}",
        "description": (
            f"Paciente: {dados['nome']}\n"
            f"Convênio: {dados['convênio']}\n"
            f"Carteirinha: {dados['carteirinha']}"
        ),
        "start": {
            "dateTime": data_hora.isoformat(),
            "timeZone": "America/Sao_Paulo"
        },
        "end": {
            "dateTime": (data_hora + timedelta(minutes=20)).isoformat(),
            "timeZone": "America/Sao_Paulo"
        }
    }

    evento_criado = service.events().insert(
        calendarId="primary",
        body=evento
    ).execute()

    print("Evento criado com sucesso:")
    print(evento_criado.get("htmlLink"))


if __name__ == "__main__":

    print("Iniciando MedinAgenda...")

    service = conectar_google_agenda()

    print("Google Agenda conectada com sucesso!")

    texto = """*AGENDAMENTO CONFIRMADO PARA O DIA 01/10/2026 ÀS 08h20*
Paciente: _Assis da silva castro_
Convênio: _AMÉRICA_
Carteirinha: _5820218605565387_

A Consulta será dentro do Hospital HSANP no setor de Hemodiálise
Endereço Rua Voluntários da Pátria, Nº 2786 1º andar - Ramal 8267
É necessário trazer um documento oficial com foto e a carteirinha do convênio para a abertura da guia de atendimento"""

    dados = extrair_dados(texto)

    data_hora = converter_data_hora(
            dados["data"],
            dados["horario"]
        )

    print("Data e horário convertidos")
    print(data_hora)