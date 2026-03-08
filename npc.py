from random import randint

listaNPC = []

def criarNPC(player_exp=0):
    level = randint(1, 10)

    novoNPC = {
        "nome": f"Monstro #{level}",
        "level": level,
        "dano": 2 * level,
        "hp": 20 * level,
        "hpMAX": 20 * level,
        "exp": 7 * level,
    }
    return novoNPC

def criarNPCs(n_NPCS, player_exp=0):
    for x in range(n_NPCS):
        listaNPC.append(criarNPC(player_exp))

def imprimirNPCs():
    for npc in listaNPC:
        print(
            f"Nome: {npc['nome']} // Level: {npc['level']} // Dano: {npc['dano']} // HP: {npc['hp']}"
        )