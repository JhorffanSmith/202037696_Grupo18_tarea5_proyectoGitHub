"""Simulación del control hidráulico del escenario 3."""


def controlar_tanque():
    monitoreo = True
    nivel = 20
    contador = 0
    while monitoreo:
        if nivel == 0 or nivel == 100:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        elif nivel < 15:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 10
        elif 15 <= nivel <= 85:
            print("Control: Operación hidráulica normal")
            nivel += 5
        else:
            print("Control: Bomba apagada - Tanque lleno")
        nivel -= 6
        contador += 1
        if contador > 20:
            print("Deteniendo ciclo después de 20 iteraciones")
            monitoreo = False
    print("Ciclo Terminado")


if __name__ == "__main__":
    controlar_tanque()
