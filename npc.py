from player import player
from random import randint

listaNPC = []

def criarNPC():
    if player['exp']==0:
         level = randint(0,10)

    
    novoNPC = {
        "nome": f"Monstro #{level}",
        "level": level,
        "dano": 2 * level,
        "hp": 20 * level,
        "hpMAX": 20 * level,
        "exp": 7 * level,
    }
    return novoNPC

def criarNPCs(n_NPCS):
    for x in range(n_NPCS):
        listaNPC.append(criarNPC())

criarNPCs(5)

def imprmirNPCs():
    for npc in listaNPC:
        print(
            f"Nome: {npc['nome']} // Level: {npc['level']} // Dano: {npc['dano']} // HP: {npc['hp']}"
        )
