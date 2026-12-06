#JHORFFAN SMITH CASTAÑO DURAN
#LENGUAJES INTERPRETADOS_ESCENARIO 3
modbus_tuf = {
    "0x01_1": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
        },                        #Tasas de flujo parametros con unidad
    "0x01_2":{
        "unit":"L/min"
    },
    "0x03":{
        "unit": "m/s",            #Unidad de medida con multiplicador, velocidad del fluiod
        "multiplier": 0.01,
        "modbus_type":"input"
    },
    "0x09":{
        "unit":"m3",
        "multiplier": 1.0,        #Acumulador unidad de medida m3
        "modbus_type":"holding"
    },
}
def mostrar_registro(clave):
    registro = modbus_tuf.get(clave) #Usamos metodo get para busqueda segura 
    if registro: #Si la busqueda de registro es existente lo imprime en orden 
        print(f"\nEspecificaciones para la dirección '{clave}':")
        for parametro, valor in registro.items():
            print(f"  - {parametro}: {valor}")
    else:
        print(f"\nNo se encontró ningún registro con la clave '{clave}'.") #Mensaje si no encuentra informacion
def main():
    print("Consulta de especificaciones del sensor TUF-2000M")
    print("Ingrese la dirección hexadecimal o nombre del registro (o 'salir' para terminar):") #Menu para interactuar con usuario
    
    while True:
        entrada = input("> ").strip() #Bucle infinito de interaccion a menos que el usuario informe que quiere salir
        if entrada.lower() in ['salir', 'exit', 'q']:
            print("Saliendo del programa...")
            break
        mostrar_registro(entrada)
if __name__ == "__main__":
    main()


