import customtkinter as ctk
from parser import extrair_dados
from google_agenda import conectar_google_agenda, converter_data_hora, criar_evento 

ctk.set_appearance_mode("System")

def processar_agendamento():
    texto = mensagem.get("1.0", "end-1c")

    dados = extrair_dados(texto)

    data_hora = converter_data_hora(
    dados["data"],
    dados["horario"]
)
    service = conectar_google_agenda()
    criar_evento(service, dados, data_hora)    

    resultado.configure(
        text=f"Data: {dados['data']}\n"
        f"Horário: {dados['horario']}\n"
        f"Paciente: {dados['nome']}\n"
        f"Convênio: {dados['convênio']}\n"
        f"Carteirinha: {dados['carteirinha']}"  
    )


janela = ctk.CTk()

janela.title("Medin Agenda")
janela.geometry("700x500")

titulo = ctk.CTkLabel(
    master=janela,
    text="Medin Agenda",
    font=("Arial",20,"bold")
)

titulo.pack(pady=20)

mensagem = ctk.CTkTextbox(
    master=janela,
    width=600,
    height=250      
)
mensagem.pack(pady=20)

botao = ctk.CTkButton(
    master=janela,
    text="Processar Agendamento",   
    command=processar_agendamento
)

botao.pack(pady=10)

resultado = ctk.CTkLabel(
    master=janela,
    text="Dados do agendamento aparecerão aqui",
    font=("Arial",16)
)
resultado.pack(pady=20)

janela.mainloop()