def extrair_dados(texto):
    
    dados = {}

    linhas = texto.splitlines()

    for linha in linhas:

        linha = linha.strip()

        if linha.lower().startswith("*agendamento confirmado"):
            partes = linha.split("DIA", 1 )

            if len(partes) > 1:
                data_hora = partes[1].strip()

                partes = data_hora.split("ÀS", 1)

                if len(partes) > 1:
                    dados["data"] = partes[0].strip()
                    dados["horario"] = partes[1].replace("*", "").strip()

                
        elif linha.lower().startswith("paciente"):
            partes = linha.split(":", 1)
            dados["nome"] = partes[1].replace("_", "").strip()

        elif linha.lower().startswith("convênio"):
            partes = linha.split(":", 1)
            dados["convênio"] = partes[1].replace("_", "").strip()

        elif linha.lower().startswith("carteirinha"):
            partes = linha.split(":", 1)
            dados["carteirinha"] = partes[1].replace("_", "").strip()

            
    return dados