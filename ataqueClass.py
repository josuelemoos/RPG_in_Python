from player import player
from random import randint

listaAtaques = []
nomesAtaques = ["lança", "espada", "desviar do inimigo", "sumonar força oculta", "bola de fogo"]

def criarAtaque():
    if player['exp']==0:
         level = randint(0,10)
    ataque = {
        "nome": f"espada #{level}",
        "level": level,
        "dano": 5*level,
        "tipo": nomesAtaques[randint(0,4)],
    }
    return ataque


def criarAtaques(n_A):
    for x in range(n_A):
        listaAtaques.append(criarAtaque())
        if listaAtaques[x]['tipo'] == "desviar do inimigo":
                listaAtaques[x]['dano'] = 0

numeroDeAtaques = 3
criarAtaques(numeroDeAtaques)

#descontinuada
def escolhasDes():
    while True:
        escolha = input("qual você escolhe guerreiro?")
        if escolha == "1":
            return 0
        elif escolha == "2":
            return 1
        elif escolha == "3":
            return 2
        else:
            print("esse ataque nao existe")

def escolhas():
    while True:
        escolha = input("qual você escolhe guerreiro?")
        for y in range(numeroDeAtaques):
            if escolha == f"{y+1}":
                if listaAtaques[y]['tipo'] == "desviar do inimigo":
                    return desviar()
                return y
            
        print("esse ataque nao existe")

def tipoAtaque():
    escolha =0
    print(f"{player['nome']} escolhe o ataque")
    for y in range(numeroDeAtaques):
        if(listaAtaques[y]=="desviar do inimigo"):
            print(f"{y+1} --- {listaAtaques[y]['tipo']} (o npc nao dara dano em voce)")
            return escolhas()
        else:
            print(f"{y+1} --- {listaAtaques[y]['tipo']} // {listaAtaques[y]['dano']} de dano\n")
    return escolhas()  
     


def atacarPlayer(npc,escNPC):
    print(f"\nnpc escolheu {listaAtaques[escNPC]['dano']}\n")
    player['hp']= player['hp'] - listaAtaques[escNPC]['dano']

def atacarNPC(npc,esc):
    if esc == -1:
        return 0
    else:
        npc['hp']= npc['hp'] - listaAtaques[esc]['dano']

def desviar():
    sorteDeDesvio = randint(0,10)
    if sorteDeDesvio > 5:
        print("seu desvio deu certo!")
        return -1 #desvio deu bom
    else:
        print("seu desvio falhou miseravelmente")
        return -2 #desvio nao deu bom