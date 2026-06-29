colunas = int(input("Quantas colunas verticais o cinema possui: "))
linhas = int(input("Quantas linhas horizontais o cinema possui: "))

cinema = []

n_poltronas = colunas * linhas
ocupadas = 0

p=0

for i in range(linhas):
    
    fileira = []
    
    for i in range(colunas):
        p=p+1 
        fileira.append(p)

    cinema.append(fileira)

# restante = cinema.copy()
restante =[]

for linha in cinema:
    restante.append(linha[:])

for j in range(len(restante) - 1, -1, -1):
    for poltrona in restante[j]:
        print( poltrona, "|", end=" ")
    print()

bilheteria = True

while bilheteria:
    menu = int(input(
        "\n****** Bilheteria ******"
        "\n 1 - Reservar poltrona\n"
        " 2 - Visualizar mapa do cinema\n"
        " 0 - Sair\n"
        "Escolha: "
    ))

    while menu not in [0, 1, 2]:
        menu = int(input("Opção inválida. Digite 0, 1 ou 2: "))

    if menu == 0:
        print("\nVolte sempre!")
        bilheteria = False
        break
    
    elif menu == 1:

        while True:

            for j in range(len(restante) - 1, -1, -1):
                for poltrona in restante[j]:
                    print(poltrona, "|", end=" ")
                print()

            print("\nNúmero de poltronas ocupadas:", ocupadas)
            print("Número de poltronas vazias:", n_poltronas - ocupadas)

            poltrona = int(input("\nDigite o número da poltrona desejada: "))

            reservado = False

            for r in range(len(restante)):

                if poltrona in restante[r]:

                    indice = restante[r].index(poltrona)
                    restante[r][indice] = "X"

                    ocupadas += 1
                    reservado = True
                    break

            if reservado:

                print("\nPoltrona reservada com sucesso!")

                mais = input("Deseja mais poltronas? (S/N) ")

                if mais.upper() != "S":
                    break

            else:

                print("\nEssa poltrona não existe ou já está ocupada, escolha outra!")
    elif menu == 2:
        for j in range(len(restante) - 1, -1, -1):
            for poltrona in restante[j]:
                print(poltrona, "|", end=" ")
            print()
