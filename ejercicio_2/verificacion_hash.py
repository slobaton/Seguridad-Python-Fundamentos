import hashlib

def sha256_of_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    return h.hexdigest()

def run():
    print("\n--- EJERCICIO 2: VERIFICACIÓN DE INTEGRIDAD CON HASHES ---\n")
    archivo1 = "ejercicio_2/doc1.txt"
    archivo2 = "ejercicio_2/doc2.txt"
    try:
        hash1 = sha256_of_file(archivo1)
        hash2 = sha256_of_file(archivo2)
        print(f"Hash de {archivo1}: {hash1}")
        print(f"Hash de {archivo2}: {hash2}")
        if hash1 == hash2:
            print("Los archivos son idénticos.")
        else:
            print("Los archivos no son idénticos.")

        print("\n--- FIN DEL EJERCICIO 2 ---\n")
    except FileNotFoundError:
        print("Faltan doc1.txt y/o doc2.txt en la carpeta ejercicio_2.")
