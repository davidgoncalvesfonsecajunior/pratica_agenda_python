#1 - Salvar Contato
def salvar_contato(agenda,nome_contato,numero_contato):
    contato = {"nome": nome_contato, "numero":numero_contato, "favorito": False}
    agenda.append(contato)
    print(f"\nContato {nome_contato}, Foi Adicionado a Agenda com Sucesso!")
    return
#2 - ver Contatos
def ver_agenda(agenda):
    print("\nLista de Contatos: ")
    for indice, contato in enumerate(agenda, start = 1):
        status = "⭐" if contato["favorito"] else " "
        nome_contato = contato["nome"]
        numero_contato = contato["numero"]
        print(f"{indice}. {nome_contato} {numero_contato} {status} ")

#3 - Editar contatos
def editar_contato(agenda, nome_contato, novo_numero):
     for indice in agenda:
        if indice["nome"] == nome_contato:
            indice["numero"] = novo_numero
            print(f"\nNúmero do Contato {nome_contato} atualizado para {novo_numero} 🎯")
    

#4 - Favoritar Contatos

def favoritar_contato(agenda, nome_contato):
    for indice in agenda:
        if indice["nome"] == nome_contato:
            if indice["favorito"] == False:
                indice["favorito"] = True
                print(f"\nNúmero do Contato {nome_contato} Favoritado ⭐")
            else:
                indice["favorito"] = False
                print(f"\nNúmero do Contato {nome_contato} Desfavoritado 💣")
    return
#5 - Deletar Contatos
def deletar_contato_agenda(agenda, nome_contato):
    for indice in agenda:
        if indice["nome"] == nome_contato:
            agenda.remove(indice)
    print(f"\nContato {nome_contato} Deletado.")
    return


#Lista chamada agenda
Contatos_agenda = []
while True:
    print("\nMenu do Gerenciador de Agenda")
    print("1. Adicionar Contato")
    print("2. Ver Contatos")
    print("3. Editar Contatos")
    print("4. Favoritar Contato")
    print("5. Deletar Contato")
    print("6. Sair")

    escolha = input("\nDigite sua escolha: ")
    if escolha == "1":
        nome_contato = input("\nDigite o Nome do Contato a ser Adicionado: ")
        numero_contato = input("\nDigite o Número do Contato a ser Adicionado: ")
        salvar_contato(Contatos_agenda, nome_contato, numero_contato)

    elif escolha == "2":
        ver_agenda(Contatos_agenda)

    elif escolha == "3":
        ver_agenda(Contatos_agenda)
        nome_contato = input("\nDigite o Nome do Contato Que Deseja Alterar: ")
        novo_numero = input("\nDigite o Novo Numero do Contato: ")
        editar_contato(Contatos_agenda, nome_contato, novo_numero)
    
    elif escolha == "4":
        ver_agenda(Contatos_agenda)
        nome_contato = input("\nDigite Nome do Contato a Ser Favoritado: ")
        favoritar_contato(Contatos_agenda, nome_contato)

    elif escolha == "5":
        ver_agenda(Contatos_agenda)
        nome_contato = input("\nDigite o Nome do Contato a ser Deletado: ")
        deletar_contato_agenda(Contatos_agenda, nome_contato)

#sair da Agenda
    elif escolha == "6":
        print("\nPrograma finalizado.")
        break