from random import randint
from ataqueClass import atacarNPC, atacarPlayer, tipoAtaque
from funcoesPlayer import levelUP

def iniciarBatalha(player, npc):
    while player.hp > 0 and npc['hp'] > 0:

        x = tipoAtaque(player)

        atacarNPC(npc, x)
        exibirInfoBatalha(player, npc)

        # se player matou npc, para
        if npc['hp'] <= 0:
            print(f"seu golpe foi fatal, npc ficou com {npc['hp']} de hp")
            print(f"o monstro foi p vala, {player.nome} ganhou {npc['exp']} de experiencia")
            player.exp += npc['exp']
            levelUP(player)
            break

        if x != -1:
            atacarPlayer(player, npc, randint(0, 2))
            exibirInfoBatalha(player, npc)

        # se mata o player, para
        if player.hp <= 0:
            print(f"golpe do NPC foi fatal, voce ficou com {player.hp} de hp")
            print(f"{player.nome} foi p vala")
            break

def exibirInfoBatalha(player, npc):
    print(f"\nplayer: {player.hp}/{player.hpMAX}")
    print("----------------------------------------------")
    print(f"NPC {npc['nome']}: {npc['hp']}/{npc['hpMAX']}\n")