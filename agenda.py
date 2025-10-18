import os
import time

lista_contatos = []


def salvar_contato(nome,telefone,email):
    contato = {"Nome":nome, "Telefone": telefone, "Email":email, "Favorito":False}
    lista_contatos.append(contato)


    os.system("clear")
    print(f"\n{"#" * 39}\nContato adicionado com sucesso!!!\n{"#" * 39}")
    time.sleep(2)

def ver_lista_contatos(apagar):
    
    os.system("clear")

    if apagar:
          for i, contato in enumerate(lista_contatos): 
            print(f'{i + 1}.\n   Nome:{contato["Nome"]}\n   Telefone:{contato["Telefone"]}\n   Email:{contato["Email"]}')

    else:

        

        favoritos = [favoritos for favoritos in lista_contatos if favoritos["Favorito"]]
        outros = [outros for outros in lista_contatos if outros["Favorito"] == False]


        print("Sua lista de favoritos:")
        for i, contato in enumerate(favoritos): 
            print(f'{i + 1}.\n   Nome:{contato["Nome"]}\n   Telefone:{contato["Telefone"]}\n   Email:{contato["Email"]}')


        print("\nSua lista de contatos:\n")
        for i, contato in  enumerate(outros):
            print(f'{i + 1}.\n   Nome:{contato["Nome"]}\n   Telefone:{contato["Telefone"]}\n   Email:{contato["Email"]}')


                

def editar_contato(numero):
    contato = lista_contatos[numero - 1]
    chaves = list(contato.keys())[:3]
    campo = str(input("\nQual o campo do seu contato você deseja atualizar:"))
    index = int(chaves.index(campo))

    if campo == chaves[index]:
        atualização = str(input(f"\nDigite o novo {chaves[index]} do contato:"))
        lista_contatos[numero - 1][chaves[index]] = atualização

        os.system("clear")
        print(f'{"#" * 39}\n{chaves[index]} do Contato atualizado com sucesso!\n{"#" * 39}')
        time.sleep(3)

        ver_lista_contatos(apagar=False)


     

def marcar_favoritos(numero):
    lista_contatos[numero -1]["Favorito"] = True

    os.system("clear")
    print(f'{"#" * 39}\nO contato de {lista_contatos[numero - 1]["Nome"]} Marcado como favorito!\n{"#" * 39}')
    time.sleep(3)

    ver_lista_contatos(apagar=False)


def apagar_contatos(numero):
    lista_contatos.pop(numero - 1)

    os.system("Clear")
    print(f'{"#" * 39}\nContato apagado com sucesso!\n{"#" * 39}')
    time.sleep(3)

    ver_lista_contatos(apagar=False)


while True:

    print("\nMenu da Agenda de contatos:")
    print("1. Salvar contato.")
    print("2. Editar contato.")
    print("3. Marcar contato como favorito.")
    print("4. Ver lista de contatos.")
    print("5. Apagar contato.")

    try:
        escolha = int(input("\nDigite sua escolha: "))

        if escolha == 1:
            nome = str(input("\nDigite o nome do contato: "))
            telefone = str(input("Digite o telefone do contato: "))
            email = str(input("Digite o email do conato: "))

            salvar_contato(nome,telefone,email)

        if escolha == 2:
            ver_lista_contatos(apagar=False)
            numero = int(input("Digite o o numero do contato que você deseja atualizar: "))
            editar_contato(numero)

        if escolha == 3:
            ver_lista_contatos(apagar=False)
            numero = int(input("\nDigite o numero do contato que você deseja marcar como favorito: "))
            marcar_favoritos(numero)


        if escolha == 4:
            os.system("clear")
            ver_lista_contatos(apagar=False)

        if escolha == 5:
            ver_lista_contatos(apagar=True)
            numero = int(input("\nDigite o numero do contato que você deseja apagar: "))
            apagar_contatos(numero)

    except ValueError as e:
        os.system("clear")
        time.sleep(2)
        print(f'\n{"#" * 50}\nO oque você digitou não é um número.\nTente novamente!!!\nERRO: {e}\n{"#" * 50}')
        time.sleep(2)
        
    
        
