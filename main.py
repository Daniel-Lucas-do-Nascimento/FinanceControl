from utilidades.utills import titulo,escolha
while True:
    titulo('FinanceControl','Sistema de Controle Financeiro')
    print('''[1] Cadastrar Despesa
[2] Cadastrar Receitas
[3] Listar Movimentações
[4] Consultar Saldo
[5] Gerenciar Categorias
[6] Definir Limites de Gasto
[7] Relátorios Financeiros
[8] Buscar Movimentações
[9] Editar Movimentações
[10] Excluir Movimentação
[0] Sair''')
    print('=' * 40)

    while True:
        try:
            op = int(input('Digite sua escolha: '))
            if op >= 0 and op <= 10:
                escolha(op)
                break
            else:
                print('Digite uma escolha Válida!')
        except ValueError:
            print('Digite um número inteiro entre os fornecidos!')

