


def nombrar_jugador():
    nombre_jugador = input ("Cual es el nombre de tu jugador?")
    return nombre_jugador

def nombrar_rival():
    nombre_rival = input ("Cual es el nombre del rival?")
    return nombre_rival 

def crear_perfiles(nombrar_jugador,nombrar_rival):
    personajes = {
        "jugador" : nombrar_jugador ,
        "vida_jugador": 100,
        "rival" : nombrar_rival,
        "vida_rival" : 100

         }
    return personajes

if __name__ == "__main__":
    print (crear_perfiles(nombrar_jugador(),nombrar_rival()))

