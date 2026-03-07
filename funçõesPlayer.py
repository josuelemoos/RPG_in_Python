from player import Player
import funçõesPlayer

def criarPlayer():
    pontos = 28
    nome = input("Você lembra seu nome? Qual é: ")
    player_class = input("""o que você era?:
    (guerreiro, arqueiro, mago?)  """)

    while 1:
        forca = int(input(f"Era forte? (1-12, você tem {pontos} sobrando): "))
        if (forca>12 or forca<1):
            print("isso é impossivel, tente lembrar novamente...")
        else:
            pontos = pontos - forca
            break

    while 1:
        inteligencia = int(input(f"Era forte? (1-12, você tem {pontos} sobrando): "))
        if (inteligencia>12 or inteligencia<1):
            print("isso é impossivel, tente lembrar novamente...")
        else:
            pontos = pontos - inteligencia
            break

    while 1:
        furtividade = int(input(f"Era forte? (1-12, você tem {pontos} sobrando): "))
        if pontos < 0:
            print("seus pontos acabaram")
            break
        if (furtividade>12 or furtividade<1):
            print("isso é impossivel, tente lembrar novamente...")
        else:
            pontos = pontos - furtividade
            break

    while 1:
        carisma = int(input(f"Era forte? (1-12, você tem {pontos} sobrando): "))
        if pontos < 0:
            print("seus pontos acabaram")
            break
        if (carisma>12 or carisma<1):
            print("isso é impossivel, tente lembrar novamente...")
        else:
            pontos = pontos - carisma
            break

    saude = 30

    player = Player(nome, player_class, forca, inteligencia, saude, furtividade, carisma)

    return player


#ja ja a gente ve isso de level
def levelUP():
        if player['exp']>=player['expMAX']:
            player['level'] += 1
            player['exp']=0
            player['expMAX']=player['expMAX']*1.3
            player['hpMAX'] += 1.3 * player['hpMAX']