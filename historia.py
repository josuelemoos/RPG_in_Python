from funcoesPlayer import criarPlayer
from npc import criarNPC
from batalhaClass import iniciarBatalha

def inicio():
    print("""
    o dia se vai, o laranja que permeia o horizonte comeca a ceder o seu lugar
    para a um azul claro que a cada minuto escurece mais e mais...
    o som das gaivotas se torna menos aparente, elas estão indo embora.
    o som do mar calmo batendo nas rochas e o assobio cada vez mais frio do vento
    tomam de conta do ambiente, mas o que está por vir?
    apesar de cansado, você precisa descobrir agora que esta retomando a consciencia.
    """)

    player = criarPlayer()

    print("""
    ao seu lado um companheiro olha para você
    - você tá bem? - ele pergunta preocupado
    - eles estão em toda parte dessa ilha, se nadarmos rapido conseguimos ir para o barco
    em que minha frota veio!!!
    - VAMOS !!!
    """)

    anw = input("(você vai ? / 1 -> sim / 2 -> não) ")
    if anw == "1":
        navio(player)
    elif anw == "2":
        terra(player)
    else:
        print("você hesita... e fica parado.")

def navio(player):
    print("\nvocê pula na água e nada com tudo que tem...")
    npc = criarNPC(player.exp)
    print(f"um {npc['nome']} aparece no caminho!\n")
    iniciarBatalha(player, npc)
    if player.hp > 0:
        print("WELCOME ABOARD HAHAHAHAHAHAHAHAHAHAHAHH")

def terra(player):
    print("U BETTER RUN HAHHHAHHAHAHAHAH")

if __name__ == "__main__":
    inicio()