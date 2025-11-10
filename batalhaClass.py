from player import player
from random import randint
from npc import listaNPC
from ataqueClass import atacarNPC, atacarPlayer, tipoAtaque

def iniciarBatalha(npc):
    while player['hp'] > 0 and npc['hp'] > 0:
        
        x = tipoAtaque()
        
        atacarNPC(npc, x)
        exibirInfoBatalha(npc)

        #se player matou npc, para
        if npc['hp'] <= 0:
                print(f"seu golpe foi fatal, npc ficou com {npc['hp']} de hp")
                print(f"o monstro foi p vala, {player['nome']} ganhou {npc['exp']} de experiencia")
                player['exp'] += npc['exp']
                
        if x != -1:
                atacarPlayer(npc,randint(0,2))
                exibirInfoBatalha(npc)

        #se mata o player para 
        if player['hp'] <= 0:
              print(f"golpe do NPC foi fatal, voce ficou com {player['hp']} de hp")
              print(f"{player['nome']} foi p vala")

    
        

def exibirInfoBatalha(npc):
    print(
        f"\nplayer: {player['hp']}/{player['hpMAX']}"
    )
    print("----------------------------------------------")
    print(
        f"NPC {npc['nome']}: {npc['hp']}/{npc['hpMAX']}\n"
    )
