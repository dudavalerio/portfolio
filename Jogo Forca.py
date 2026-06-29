import random
from random import choice

banco = [
    "gato", "cachorro", "coelho", "cavalo", "vaca",
    "porco", "galinha", "pato", "ovelha", "cabra",
    "tigre", "zebra", "girafa", "macaco", "urso",
    "lobo", "raposa", "veado", "cobra", "tartaruga",
    "sapo", "pinguim", "golfinho", "baleia", "polvo",
    "lagosta", "caranguejo", "camelo", "esquilo", "hamster",
    "papagaio", "coruja", "abelha", "formiga", "aranha",
    "castor", "doninha", "gorila", "bufalo", "puma",

    "banana", "pera", "uva", "laranja", "abacaxi",
    "kiwi", "manga", "ameixa", "cereja", "abacate",
    "coco", "goiaba", "arroz", "feijao", "lasanha",
    "pizza", "bolo", "sorvete", "chocolate", "biscoito",
    "queijo", "presunto", "ovo", "peixe", "costela",
    "salada", "cenoura", "alface", "tomate", "pepino",
    "milho", "ervilha", "mandioca", "pipoca", "amendoim",
    "castanha", "iogurte", "abobora", "repolho", "cebola",

    "janela", "cadeira", "mesa", "porta", "telhado",
    "caderno", "lapis", "caneta", "borracha", "livro",
    "mochila", "camisa", "calca", "sapato", "meia",
    "fogao", "geladeira", "espelho", "tapete", "travesseiro",
    "martelo", "parafuso", "pincel", "balde", "escada"
]   

n_partidas = 0
vitorias = 0
derrotas = 0

while True:

    menu = int(input(
        '\n1 - Jogar\n'
        '2 - Ver estatísticas\n'
        '3 - Ver regras\n'
        '0 - Sair\n'
        'Escolha: '
    ))

    if menu == 0:
        print("Até logo!")
        break

    elif menu == 3:
        print("\nREGRAS")
        print("- Adivinhe a palavra secreta.")
        print("- Digite uma letra por vez.")
        print("- Você possui 6 erros permitidos.")
        print("- Letras repetidas não são aceitas.")
        print("- Vence ao descobrir toda a palavra.")

    elif menu == 2:

        if n_partidas > 0:
            taxa = (vitorias / n_partidas) * 100
        else:
            taxa = 0

        print(f"\nPartidas jogadas: {n_partidas}")
        print(f"Vitórias: {vitorias}")
        print(f"Derrotas: {derrotas}")
        print(f"Taxa de vitória: {taxa:.1f}%")

    elif menu == 1:

        n_partidas += 1

        secreta = choice(banco)

        erro = 0

        letra_digitada = []

        estado_atual = ["_"] * len(secreta)

        boneco = [
            '',
            ' O',
            ' O\n |',
            ' O\n/|',
            ' O\n/|\\',
            ' O\n/|\\\n/',
            ' O\n/|\\\n/ \\'
        ]

        print('\nxx xx xx Jogo da Forca xx xx xx')

        print("\n", ' '.join(estado_atual))

        while erro < 6 and ''.join(estado_atual) != secreta:

            letra = input('\nDigite uma letra: ').lower()

            while letra in letra_digitada:
                print("Você já digitou esta letra!")
                letra = input('Digite outra letra: ').lower()

            letra_digitada.append(letra)

            if letra in secreta:

                print(f'\nA letra "{letra.upper()}" faz parte da palavra!\n')

                for i in range(len(secreta)):
                    if letra == secreta[i]:
                        estado_atual[i] = letra

            else:

                erro += 1

                print(f'\nA letra "{letra}" não faz parte da palavra.\n')

            print(boneco[erro])

            print("\n", ' '.join(estado_atual))

            print("\nLetras digitadas:", letra_digitada)

            print(f'Erros: {erro} de 6')

            print(f'Tentativas restantes: {6 - erro}')

        if erro == 6:

            print("\nENFORCADO!")
            print("A palavra era:", secreta)

            derrotas += 1

        else:

            print("\nPARABÉNS! Você acertou a palavra!")
            print("A palavra era:", secreta)

            vitorias += 1

    else:
        print("Opção inválida.")