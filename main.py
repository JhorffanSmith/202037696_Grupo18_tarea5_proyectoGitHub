"""Punto de entrada del sistema integrado del escenario 3."""

from control_hidraulico import controlar_tanque
from sensor_ultrasonico import consultar_sensor


def main():
    while True:
        print("\nSistema de automatización hidráulica")
        print("1. Control hidráulico")
        print("2. Consulta del sensor ultrasónico")
        print("3. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            controlar_tanque()
        elif opcion == "2":
            consultar_sensor()
        elif opcion == "3":
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
