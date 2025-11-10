player = {
    "nome": "josivan",
    "level": 1,
    "exp": 0,
    "expMAX": 50,
    "hp": 100,
    "hpMAX": 100,
    "dano": 25,
}


def levelUP():
     if player['exp']>=player['expMAX']:
          player['level'] += 1
          player['exp']=0
          player['expMAX']=player['expMAX']*1.3
          player['hpMAX'] += 1.3 * player['hpMAX']