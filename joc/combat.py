import random
vida = 100
def combate_damage():
    damage = random.randint(5,20)
    return damage

def combate_por_turno(vida):
    turno = 1
    while vida > 0:
        damage_players = combate_damage()
        vida -= damage_players
        if vida <= 0:
            vida = 0
        print(f"Turno {turno}: recibe {damage_players} de daño. Vida restante: {vida}") 
        turno += 1
    return "Combate terminado"


if __name__ == "__main__":
    print(combate_por_turno(vida))                                          
