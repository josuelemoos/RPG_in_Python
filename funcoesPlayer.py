from player import Player

def criarPlayer():
    pontos = 28

    nome = input("Você lembra seu nome? Qual é: ")
    player_class = input("o que você era?:\n(guerreiro, arqueiro, mago?) ")

    while True:
        try:
            forca = int(input(f"Qual sua força? (1-12, você tem {pontos} sobrando): "))
        except ValueError:
            print("isso é impossivel, tente lembrar novamente...")
            continue
        if forca > 12 or forca < 1 or forca > pontos:
            print("isso é impossivel, tente lembrar novamente...")
        else:
            pontos -= forca
            break

    while True:
        try:
            inteligencia = int(input(f"Qual sua inteligência? (1-12, você tem {pontos} sobrando): "))
        except ValueError:
            print("isso é impossivel, tente lembrar novamente...")
            continue
        if inteligencia > 12 or inteligencia < 1 or inteligencia > pontos:
            print("isso é impossivel, tente lembrar novamente...")
        else:
            pontos -= inteligencia
            break

    while True:
        try:
            furtividade = int(input(f"Qual sua furtividade? (1-12, você tem {pontos} sobrando): "))
        except ValueError:
            print("isso é impossivel, tente lembrar novamente...")
            continue
        if furtividade > 12 or furtividade < 1 or furtividade > pontos:
            print("isso é impossivel, tente lembrar novamente...")
        else:
            pontos -= furtividade
            break

    while True:
        try:
            carisma = int(input(f"Qual seu carisma? (1-12, você tem {pontos} sobrando): "))
        except ValueError:
            print("isso é impossivel, tente lembrar novamente...")
            continue
        if carisma > 12 or carisma < 1 or carisma > pontos:
            print("isso é impossivel, tente lembrar novamente...")
        else:
            pontos -= carisma
            break

    player = Player(
        nome=nome,
        player_class=player_class,
        forca=forca,
        inteligencia=inteligencia,
        saude=30,
        furtividade=furtividade,
        carisma=carisma
    )

    return player


def levelUP(player):
    if player.exp >= player.expMAX:
        player.level += 1
        player.exp = 0
        player.expMAX = int(player.expMAX * 1.3)
        player.hpMAX = int(player.hpMAX * 1.3)
        player.hp = player.hpMAX
        print(f"LEVEL UP! {player.nome} agora é level {player.level}!")