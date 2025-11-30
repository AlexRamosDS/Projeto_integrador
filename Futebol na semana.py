import random

# Lista com 28 jogadores
jogadores = [
    "Jogador1", "Jogador2", "Jogador3", "Jogador4", "Jogador5", "Jogador6", "Jogador7",
    "Jogador8", "Jogador9", "Jogador10", "Jogador11", "Jogador12", "Jogador13", "Jogador14",
    "Jogador15", "Jogador16", "Jogador17", "Jogador18", "Jogador19", "Jogador20", "Jogador21",
    "Jogador22", "Jogador23", "Jogador24", "Jogador25", "Jogador26", "Jogador27", "Jogador28"
]

def sortear_times(): #criei uma função chamada Sortear_times
    random.shuffle(jogadores)
    return [jogadores[i:i+7] for i in range(0, len(jogadores), 7)]

# Sorteio inicial
times = sortear_times()

# Exibir todos os times inicialmente
for idx, time in enumerate(times, start=1):
    print(f"\n===== Time {idx} =====")
    for jogador in time:
        print(jogador)

# Loop de interação
while True: #laço de repetição
    try:
        selecionado = int(input("\nDigite o número do time que deseja visualizar novamente (1 a 4): "))
    except ValueError:
        print("Entrada inválida! Digite apenas números.")
        continue

    if 1 <= selecionado <= 4:
        print(f"\n>>> Você escolheu o Time {selecionado}:")
        for jogador in times[selecionado - 1]:
            print(jogador)
    else:
        print("Número inválido! Escolha entre 1 e 4.")

    # Menu de opções
    print("\nO que você deseja fazer agora?")
    print("1 - Exibir outro time")
    print("2 - Exibir todos os times")
    print("3 - Sortear novos times")
    print("4 - Finalizar programa")

    try:
        opcao = int(input("Digite sua opção: "))
    except ValueError:
        print("Entrada inválida! Digite apenas números.")
        continue

    if opcao == 1:
        continue  # volta para escolher outro time
    elif opcao == 2:
        for idx, time in enumerate(times, start=1):
            print(f"\n===== Time {idx} =====")
            for jogador in time:
                print(jogador)
    elif opcao == 3:
        times = sortear_times()
        print("\n>>> Novos times sorteados!")
        for idx, time in enumerate(times, start=1):
            print(f"\n===== Time {idx} =====")
            for jogador in time:
                print(jogador)
               
    elif opcao == 4:
        print("\nSorteio finalizado. Bom jogo!")
        break

    else:
        print("Opção inválida! Escolha 1, 2, 3 ou 4.")

