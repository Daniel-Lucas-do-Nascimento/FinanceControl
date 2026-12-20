from service.services import cadastro_receita

def titulo(texto,subtexto):
    print('\033[34m='*40)
    print(texto.center(40))
    print(subtexto.center(40))
    print('='*40)


def escolha(op):
    if op == 2:
        receita = cadastro_receita()
        print(receita)
    else:
        print('Ainda não temos função para essa Escolha!')


    