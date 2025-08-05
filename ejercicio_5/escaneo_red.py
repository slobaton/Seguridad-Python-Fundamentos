def run():
    print("\n--- EJERCICIO 5: ESCANEO DE RED CON SCAPY ---\n")
    try:
        from scapy.all import ARP, Ether, srp
    except ImportError:
        print("Scapy no está instalado")
        return

    red = input("Introduce la red a escanear (ej: 192.168.1.0/24): ").strip()
    if not red:
        red = "192.168.1.0/24"
    print(f"Escaneando {red}...")
    try:
        paquete = Ether(dst="ff:ff:ff:ff:ff:ff")/ARP(pdst=red)
        resultado = srp(paquete, timeout=2, verbose=0)[0]
        if not resultado:
            print("No se detectaron hosts activos.")
            return
        print("Hosts activos en la red:")
        for _, recibido in resultado:
            print(f"IP: {recibido.psrc}     | MAC: {recibido.hwsrc}")
    except PermissionError:
        print("Permiso denegado ejecuta como super usuario.")
    except Exception as e:
        print(f"Error durante el escaneo: {e}")

    print("\n--- FIN DEL EJERCICIO 5 ---\n")
