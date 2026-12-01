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
            nome = dados[0]
            print(f'[{num}] {nome}')

        escolha = input('opção: ').strip()
        if not escolha.isdigit() or int(escolha) not in taxas:
            print('Moeda inválida!')
            continue

        tipo = int(escolha)
        nome_moedas = taxas[tipo][0]
        multiplicador = taxas[tipo][1]

        while True:
            entrada = input(f'Quantidade de {nome_moedas}: ').strip().replace(',', '.')
            if entrada.replace('.', '', 1).isdigit():
                qtd = float(entrada)
                break
            else:
                print('Entrada inválida! Digite apenas números positivos.')

        resultado = qtd * multiplicador
        print(f'\nResultado: Đ {resultado:,.2f}')

    elif opcao == '2':
        while True:
            entrada = input('\nValor em Denares (Đ): ').strip().replace(',', '.')
            if entrada.replace('.', '', 1).isdigit():
                valor_denar = float(entrada)
                break
            else:
                print('Entrada inválida! Digite apenas números positivos.')

        print('\nEquivalência no continente:')
        for chaves, dados in taxas.items():
            nome = dados[0]
            multiplicador = dados[1]
            convertido = valor_denar / multiplicador
            print(f'• {nome}: {convertido:,.2f}')

    else:
        print('Opção inválida! Tente novamente.')
    