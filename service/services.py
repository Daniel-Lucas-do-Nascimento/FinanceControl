from datetime import date


def subtitulo(texto):
    print('=' * 30)
    print(texto.center(30))
    print('='*30)



def cadastro_receita():
    subtitulo('Cadastro de Receita')
    data = date.today()
    descricao = input('Digite um título para a receita: ')
    while True:
        try:
            valor = float(input('Digite o valor da receita: '))
            break
        except ValueError:
            print('Valor inválido. Digite um número válido.')

    
    while True:
            categoria = input('Digite a categoria da receita: [Trabalho, Aniversário,outro] ')
            categoria = categoria.strip().lower()
            if categoria in ['trabalho','aniversário','outro']:
                break
            else:
                print('Digite uma das categoria oferecidas!')


    while True:
         forma_de_pagamento = input('Digite a forma de pagamento: [Pix, Dinheiro, Cartão] ')
         forma_de_pagamento = forma_de_pagamento.strip().lower()
         if forma_de_pagamento in ['pix','cartão','dinheiro']:
            break
         else:
             print('Digite uma das opções fornecidas!')

    observacao = input('Digite uma Observação: (Opcional) ')

    receita_nova = {'Descrição': descricao,
                    'Valor':f'R${valor:.2f}',
                    'Categoria': categoria,
                    'Data de Recebimento' : data,
                    'Forma de Recebimento' : forma_de_pagamento,
                    'Observação': observacao}

    for f,k in receita_nova.items():
        print(f'{f}: {k}')


