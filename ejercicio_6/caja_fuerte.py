import json
import os

from cryptography.fernet import Fernet

KEY_FILE = "ejercicio_6/clave.key"
DATA_FILE = "ejercicio_6/caja_fuerte.json"

def run():
    print("\n--- EJERCICIO 6: CAJA FUERTE DIGITAL ---\n")
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        print("Clave creada y guardada en ejercicio_6/clave.key.")
    else:
        key = open(KEY_FILE, "rb").read()
    fernet = Fernet(key)

    while True:
        print("1. Guardar nuevo dato")
        print("2. Ver datos guardados")
        print("0. Salir a menú principal")
        op = input("Elige una opción: ")
        if op == "1":
            print("\033[93mPrimero se te pedirá una etiqueta y luego el dato secreto. Ambos serán almacenados en la caja fuerte como 'etiqueta': 'dato secreto cifrado'.\033[0m")
            etiqueta = input("Etiqueta (ej: correo, password, etc): ")
            secreto = input("Dato secreto: ")
            token = fernet.encrypt(secreto.encode()).decode()
            try:
                with open(DATA_FILE, "r") as f:
                    data = json.load(f)
            except:
                data = {}
            data[etiqueta] = token
            with open(DATA_FILE, "w") as f:
                json.dump(data, f)
            print("Dato guardado y cifrado.")
        elif op == "2":
            try:
                with open(DATA_FILE, "r") as f:
                    data = json.load(f)
                print("\t\033[96mDatos almacenados:\033[0m")
                for k, v in data.items():
                    try:
                        print(f"\t\t\033[96m{k}: {fernet.decrypt(v.encode()).decode()}\033[0m")
                    except:
                        print(f"{k}: <No se pudo descifrar>")
            except:
                print("No hay datos almacenados.")
        elif op == "0":
            break
        else:
            print("Opción no válida.")

    print("\n--- FIN DEL EJERCICIO 5 ---\n")
