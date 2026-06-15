#!/usr/bin/env python3
import random
import sys

def generate_key():
    print("========================================")
    print("   GENERADOR DE CLAVES DE SISTEMA")
    print("========================================")
    print("[*] Iniciando proceso...")
    
    key = random.randint(100000, 999999)
    
    print(f"[+] Clave segura generada: SYS-{key}")
    print("[*] Proceso finalizado.")

if __name__ == "__main__":
    generate_key()
