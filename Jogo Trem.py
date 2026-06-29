
import random
from random import choice

obstaculos = [
    ["Ponte Danificada", 
     "Será necessário manter apenas a primeira metade ou a segunda metade do trem.", 
     "Escolha: 1- Primeira metade / 2 - Segunda metade "], 
    ["Trilho Alternado", 
     "Será necessário manter apenas os vagões pares ou os ímpares.",
      "Escolha: 1 - Vagões em posições pares / 2 - Vagões em posições ímpares" ], 
    ["Desvio de Emergência", 
     "Escolha: 1 - Primeiro terço / 2 - Terço central 3 - Último terço "], 
    ["Túnel Estreito", 
     "Apenas a região central do trem consegue atravessar. Determinar o tamanho (50%, por exemplo)",
     ], 
    ["Tempestade",
     "Será necessario abandonar uma parte da carga, escolha entre a primeira ou segunda metade ou ainda alterne os vagões.",
     "Escolha: 1 - Primeira metade / 2 - Segunda metade / 3 - Vagões alternados"], 
    ["Viaduto Antigo",
     "Apenas os primeiros 75% ou os últimos 75% dos vagões poderão seguir."], 
    ["Travessia Rápida",
     "Será necessário manter um em cada dois vagões ou um em cada três vagões.",
     "Escolha: 1 - Manter um em cada dois vagões / 2 - Manter um em cada três vagões" ],
    ["Zona de Manutenção", "2 vagões das extremidades precisam ser abandonados para manutenção."],
    ["Curva Acentuada",
     "Será necessário manter apenas entre 20% e 80% do trem para passar pela curva."],
    ["Vistoria",
     "Mantém apenas os vagões entre 25% e 75%, pulando de 2 em 2."]
]


trem=[]

vagoes = random.randint(24, 40)

i=0

for i in range(vagoes):
    ouro = random.randint(1, 100)
    trem.append(ouro)

total_ouro = 0

for barra in trem:
    total_ouro = total_ouro + barra

meta = total_ouro/len(trem)

print("Meta da missão: entregar pelo menos ", meta," barras de ouro. ")

etapas = 10

consultas = 3

print("Durante a viagem você terá direito a 3 consultas na carga")
print("1 - Scanner ",
      " Informa em qual metade está o vagão mais valioso",
      "2 - Drone ",
      " Mostra a soma exata de uma metade escolhida pelo jogador.",
      "3 - Radar",
      " Indica qual quarto do trem possui mais ouro. ")
print("A viagem começa aqui!")

scanner = True
drone = True
radar = True

q = len(trem) // 4
q1 = sum(trem[:q])
q2 = sum(trem[q:2*q])
q3 = sum(trem[2*q:3*q])
q4 = sum(trem[3*q:])


l=1
while l <= etapas:

    print("ETAPA ", l)

    caminho_a = random.choice(obstaculos)
    caminho_b = random.choice(obstaculos)

    while caminho_b == caminho_a:
        caminho_b = random.choice(obstaculos)

    print("Caminho A:", caminho_a[0], caminho_a[1])
    print("Caminho B:", caminho_b[0], caminho_b[1])

    if consultas > 0:
        consulta = input("Deseja realizar alguma consulta?(S/N)")
        if consulta == "S":
            consultas = consultas - 1
            opcao = int(input("1 - Scanner: Informa em qual metade está o vagão mais valioso\n"
                "2 - Drone: Mostra a soma exata de uma metade escolhida pelo jogador\n"
                "3 - Radar: Indica qual quarto do trem possui mais ouro\n"
                "Escolha uma das opções:"))
            if opcao == 1 and scanner:
                metade = len(trem) // 2
                primeira = trem[:metade]
                segunda = trem[metade:]

                if max(primeira) > max(segunda):
                    print("O vagão mais valioso está na primeira metade")
                else:
                    print("O vagão mais valioso está na segunda metade")
                
                scanner = False

            elif opcao == 2 and drone:
                metade = len(trem) // 2
                opcao = int(input("1-Primeira metade / 2-Segunda metade: "))

                if opcao == 1:
                    print(sum(trem[:metade]))
                else:
                    print(sum(trem[metade:]))
                
                drone = False

            elif opcao == 3 and radar:
                maior = max(q1, q2, q3, q4)

                if maior == q1:
                    print("Primeiro quarto")
                elif maior == q2:
                    print("Segundo quarto")
                elif maior == q3:
                    print("Terceiro quarto")
                else:
                    print("Último quarto")
                
                radar = False

            else: 
                consultas = consultas + 1
                print("Nenhuma consulta foi realizada, a opção selecionada não está disponível")
    
    caminho =int(input("1 - Caminho A\n"
                        " 2 - Caminho B\n"
                        "Escolha um dos caminhos:"))

    if caminho == 1:
        obstaculo = caminho_a
    else:
        obstaculo = caminho_b

    nome = obstaculo[0]

    if nome == "Ponte Danificada":

        metade = len(trem) // 2

        escolha = int(input(obstaculo[2]))

        if escolha == 1:
            trem = trem[:metade]

        else:
            trem = trem[metade:]

    elif nome == "Trilho Alternado":

        escolha = int(input(obstaculo[2]))

        if escolha == 1:
            trem = trem[::2]

        else:
            trem = trem[1::2]
    
    elif nome == "Desvio de Emergência":

        terco = len(trem) // 3

        escolha = int(input(obstaculo[2]))

        if escolha == 1:
            trem = trem[:terco]

        elif escolha == 2:
            trem = trem[terco:2*terco]

        else:
            trem = trem[2*terco:]

    elif nome == "Túnel Estreito":

        inicio = len(trem) // 4
        fim = 3 * len(trem) // 4

        trem = trem[inicio:fim]
    
    elif nome == "Tempestade":

        metade = len(trem) // 2

        escolha = int(input(obstaculo[2]))

        if escolha == 1:
            trem = trem[:metade]

        elif escolha == 2:
            trem = trem[metade:]

        else:
            trem = trem[::2]

    elif nome == "Viaduto Antigo":

        limite = int(len(trem) * 0.75)

        escolha = int(input("1 - Primeiros 75% / 2 - Últimos 75%: "))

        if escolha == 1:
            trem = trem[:limite]

        else:
            trem = trem[len(trem)-limite:]
    
    elif nome == "Travessia Rápida":

        escolha = int(input(obstaculo[2]))

        if escolha == 1:
            trem = trem[::2]

        else:
            trem = trem[::3]
    
    elif nome == "Zona de Manutenção":
        trem = trem[2:-2]

    elif nome == "Curva Acentuada":
        inicio = len(trem) // 5
        fim = len(trem) * 4 // 5

        trem = trem[inicio:fim]
    
    elif nome == "Vistoria":
        inicio = len(trem) // 4
        fim = len(trem) * 3 // 4

        trem = trem[inicio:fim:2]
    l=l+1

    

print("Quantidade de vagões:", len(trem) )
print("Primeiro quarto:\n aproximadamente ", int(q1 * random.uniform(0.9, 1.1)), " barras") 
print("Segundo quarto:\n aproximadamente ", int(q2 * random.uniform(0.9, 1.1)), " barras ") 
print("Terceiro quarto:\n aproximadamente ", int(q3 * random.uniform(0.9, 1.1))," barras ")
print("Último quarto: \n aproximadamente ", int(q4 * random.uniform(0.9, 1.1))," barras") 

ouro_final = sum(trem)
if ouro_final >= meta:
    print("Você completou a missão com sucesso")
else:
    print("Você não conseguiu completar a missão")






