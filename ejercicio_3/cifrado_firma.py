from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding

def run():
    print("\n--- EJERCICIO 3: CIFRADO ASIMÉTRICO Y FIRMA DIGITAL ---\n")
    # Generar claves RSA
    priv_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    pub_key = priv_key.public_key()

    mensaje = b"Certificado: Sergio Lobaton, curso Seguridad Informatica"
    # Cifrar mensaje con clave pública
    cifrado = pub_key.encrypt(
        mensaje,
        padding.OAEP(
            mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    print("Mensaje cifrado:", cifrado)

    # Desencriptar con clave privada
    descifrado = priv_key.decrypt(
        cifrado,
        padding.OAEP(
            mgf=padding.MGF1(hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    print("Mensaje descifrado:", descifrado.decode())

    # Firmar el mensaje
    firma = priv_key.sign(
        mensaje,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    # Verificar firma
    try:
        pub_key.verify(
            firma,
            mensaje,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        print("Firma válida.")
    except Exception:
        print("Firma inválida.")

    print("\n--- FIN DEL EJERCICIO 3 ---\n")
