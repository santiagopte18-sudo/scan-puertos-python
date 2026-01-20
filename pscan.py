#!/usr/bin/env python3
import socket
import argparse
from datetime import datetime

# -------- BANNER --------
print("""
██████╗ ███████╗ ██████╗ █████╗ ███╗   ██╗
██╔══██╗██╔════╝██╔════╝██╔══██╗████╗  ██║
██████╔╝███████╗██║     ███████║██╔██╗ ██║
██╔═══╝ ╚════██║██║     ██╔══██║██║╚██╗██║
██║     ███████║╚██████╗██║  ██║██║ ╚████║
╚═╝     ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
      Simple Port Scanner - Python
""")

# -------- ARGUMENTOS --------
parser = argparse.ArgumentParser(description="Escáner de puertos básico")
parser.add_argument("-t", "--target", required=True, help="IP objetivo")
parser.add_argument("-p", "--ports", default="1-1024", help="Rango de puertos ej: 1-1024")
parser.add_argument("-o", "--output", help="Guardar resultados en archivo")

args = parser.parse_args()

target = args.target
start_port, end_port = map(int, args.ports.split("-"))

print(f"[+] Objetivo: {target}")
print(f"[+] Puertos: {start_port}-{end_port}")
print(f"[+] Inicio: {datetime.now()}\n")

# -------- ESCANEO --------
try:
    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)

        result = s.connect_ex((target, port))
        if result == 0:
            msg = f"[+] Puerto {port} ABIERTO"
            print(msg)

            if args.output:
                with open(args.output, "a") as f:
                    f.write(msg + "\n")

        s.close()

except KeyboardInterrupt:
    print("\n[!] Escaneo interrumpido")
except socket.gaierror:
    print("[!] Host inválido")
except socket.error:
    print("[!] Error de conexión")

print(f"\n[+] Fin: {datetime.now()}")
