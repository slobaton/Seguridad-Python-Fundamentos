import sys

from ejercicio_1.cifrado_desencriptado import run as run_ej1
from ejercicio_2.verificacion_hash import run as run_ej2
from ejercicio_3.cifrado_firma import run as run_ej3
from ejercicio_4.dns_whois import run as run_ej4
from ejercicio_5.escaneo_red import run as run_ej5
from ejercicio_6.caja_fuerte import run as run_ej6

ejercicios = [
    ("\033[32mCifrado y Desencriptado de Información\033[0m", run_ej1),
    ("\033[32mVerificación de Integridad con Hashes\033[0m", run_ej2),
    ("\033[32mCifrado Asimétrico y Firma Digital\033[0m", run_ej3),
    ("\033[32mAnálisis Básico de DNS y WHOIS\033[0m", run_ej4),
    ("\033[32mEscaneo de Red con Scapy\033[0m", run_ej5),
    ("\033[32mCaja Fuerte Digital\033[0m", run_ej6),
]

def mostrar_lista():
    print("\033[32m\n===== TRABAJO PRÁCTICO N°1: Fundamentos de Seguridad Informática =====\033[0m\n")
    for idx, (nombre, _) in enumerate(ejercicios, 1):
        print(f"{idx}. {nombre}")
    print("0. \033[32mSalir\033[0m\n")

def main():
    while True:
        mostrar_lista()
        try:
            opcion = int(input("\033[32m¿Qué ejercicio deseas ejecutar? (1-6, 0 para salir): \033[0m"))
            if opcion == 0:
                print("Saliendo. ¡Hasta luego!")
                sys.exit()
            elif 1 <= opcion <= len(ejercicios):
                ejercicios[opcion-1][1]()
            else:
                print("Opción inválida. Intenta de nuevo.\n")
        except ValueError:
            print("Por favor ingresa un número válido.\n")

if __name__ == "__main__":
    main()
