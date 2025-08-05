import socket
import whois

def run():
    print("\n--- EJERCICIO 4: ANÁLISIS BÁSICO DE DNS Y WHOIS ---")
    dominio = input("Ingresa el nombre de dominio (ejemplo: google.com): ").strip()
    if not dominio:
        print("Dominio vacío.")
        return
    # Obtener IPs
    try:
        ips = socket.gethostbyname_ex(dominio)[2]
        print(f"IPs asociadas a {dominio}: {ips}")
    except Exception as e:
        print(f"No se pudo obtener IPs: {e}")

    # WHOIS
    try:
        info = whois.whois(dominio)
        print("Registrante:", info.get('org'))
        print("Fecha de creación:", info.get('creation_date'))
    except Exception as e:
        print(f"No se pudo obtener información WHOIS: {e}")

    # DNS públicos
    try:
        import dns.resolver
        ns = dns.resolver.resolve(dominio, 'NS')
        print("Servidores DNS públicos:")
        for r in ns:
            print("-", r.to_text())
    except Exception as e:
        print(f"No se pudo obtener servidores DNS públicos: {e}")

    print("\n--- FIN DEL EJERCICIO 4 ---\n")
