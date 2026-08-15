from parser import extrair_dados

def mostrar_dados(dados):

    print("Paciente: " , dados["nome"])
    print("Convênio: " , dados["convênio"])
    print("Carteirinha: " , dados["carteirinha"])

def main():

    texto = input("cole a mensagem no Whatsapp: ")

    dados = extrair_dados(texto)

    mostrar_dados(dados)

if __name__ == "__main__":
    main()
