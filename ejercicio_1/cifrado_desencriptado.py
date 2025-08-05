from cryptography.fernet import Fernet


def run():
    print("\n--- EJERCICIO 1: CIFRADO Y DESENCRIPTADO DE INFORMACIÓN ---\n")
    # Generando clave
    key = Fernet.generate_key()
    f = Fernet(key)
    print(f"Clave generada: {key.decode()}")

    # Cifrarando un mensaje simple
    mensaje = b"Este es un mensaje secreto de prueba."
    token = f.encrypt(mensaje)
    print("Mensaje cifrado:", token)
    print("Mensaje descifrado:", f.decrypt(token).decode())

    # Cifrar y descifrar el archivo info.txt
    try:
        print("\n--- Cifrado y desencriptado de archivos ---\n")
        with open("ejercicio_1/info.txt", "rb") as infile:
            data = infile.read()
        token_file = f.encrypt(data)
        with open("ejercicio_1/info_cifrado.txt", "wb") as outfile:
            outfile.write(token_file)
        print("Archivo info.txt cifrado como info_cifrado.txt")

        # Descifrar
        with open("ejercicio_1/info_cifrado.txt", "rb") as infile:
            data_enc = infile.read()
        with open("ejercicio_1/info_descifrado.txt", "wb") as outfile:
            outfile.write(f.decrypt(data_enc))
        print("Archivo info_cifrado.txt descifrado como info_descifrado.txt")

        print("\n--- FIN DEL EJERCICIO 1 ---")
    except FileNotFoundError:
        print("No se encontró info.txt en la carpeta ejercicio_1")
