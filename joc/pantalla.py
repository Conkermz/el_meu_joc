def estado_jugador(datos):
   print(f"<<{datos['jugador']}>>")
   print(f"Tiene {datos['vida_jugador']} de vida")
   print("------------------------------")
   print(f"<<{datos['rival']}>>")
   print(f"Tiene {datos['vida_rival']} de vida")




def ganador(datos):
   print("Ha ganado el jugadooooooor.......")
   if datos["jugador"] > 0:
       print(f"<<{datos['jugador']}>>")
   else:
       print(f"<<{datos['rival']}>>")


if __name__ == "__main__":
   estado_jugador(datos)

