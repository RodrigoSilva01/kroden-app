taxas = {
    1: ('Krona de ouro', 200.0),
    2: ('Krona de prata', 10.0),
    3: ('xelim', 1.0),
    4: ('cobre', 0.10),
}

while True:
    print('\n' + '=' * 35)
    print('         KRODEN - TERMINAL')
    print('[1] Krona -> Denar (Đ)')
    print('[2] Denar (Đ) -> Krona')
    print('[0] Sair')

    opcao = input('\nEscolha uma opção: ').strip()

    if opcao == '0':
        print('Encerrando o KroDen...')
        break

    elif opcao == '1':
        print('Qual moeda você tem?')
        for num, dados in taxas.items():
            nome = dados
            print(f'[{num}] {nome}')

        escolha = input('opção: ').strip()
        if not escolha.isdigit() or int(escolha) not in taxas:
            print('Moeda inválida!')
            continue

        tipo = int(escolha)
        nome_moedas = taxas[tipo]
        multiplicador = taxas[tipo]

        while True:
            entrada = input(f'Quantida de {nome_moedas}: ').strip().replace(',' '.')