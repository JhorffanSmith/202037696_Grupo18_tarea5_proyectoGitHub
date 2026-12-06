"""Consulta local de especificaciones del sensor TUF-2000M."""

MODBUS_TUF = {
    "0x01_1": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x01_2": {"unit": "L/min"},
    "0x03": {"unit": "m/s", "multiplier": 0.01, "modbus_type": "input"},
    "0x09": {"unit": "m3", "multiplier": 1.0, "modbus_type": "holding"},
}


def mostrar_registro(clave):
    registro = MODBUS_TUF.get(clave)
    if registro:
        print(f"\nEspecificaciones para la dirección '{clave}':")
        for parametro, valor in registro.items():
            print(f"  - {parametro}: {valor}")
    else:
        print(f"\nNo se encontró ningún registro con la clave '{clave}'.")


def consultar_sensor():
    print("Consulta de especificaciones del sensor TUF-2000M")
    print("Ingrese la clave del registro (o 'salir' para terminar):")
    while True:
        entrada = input("> ").strip()
        if entrada.lower() in ("salir", "exit", "q"):
            print("Saliendo del programa...")
            break
        mostrar_registro(entrada)


if __name__ == "__main__":
    consultar_sensor()
