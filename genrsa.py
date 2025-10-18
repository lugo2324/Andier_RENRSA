#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de Claves RSA
Genera un par de claves pública/privada RSA usando números primos
"""

import random


def validar_entrada():
    """Solicita y valida números primos del usuario"""
    try:
        p = int(input("Introduce un número primo p: "))
        q = int(input("Introduce un número primo q: "))
        e = int(input("Introduce el valor de e (coprimo con φ(n)): "))
        
        # Validar que p y q sean primos
        if not (es_primo(p) or not es_primo(q)):
            raise ValueError("p y q deben ser números primos.")
        
        # Validar que p y q sean diferentes
        if p == q:
            raise ValueError("p y q deben ser diferentes")
        
        # Calcular n y phi(n)
        n = p * q
        phi_n = (p - 1) * (q - 1)
        
        # Verificar que e sea coprimo con phi(n)
        if e <= 1 or e >= phi_n:
            raise ValueError("e debe estar entre 1 y φ(n)")
        
        if gcd(e, phi_n) != 1:
            raise ValueError("e debe ser coprimo con φ(n)")
        
        # Calcular d (inverso modular de e)
        d = mod_inverso(e, phi_n)
        
        print("\n=== Resultados ===")
        print(f"p = {p}")
        print(f"q = {q}")
        print(f"n = p × q = {n}")
        print(f"φ(n) = (p - 1) × (q - 1) = {phi_n}")
        print(f"e = {e}")
        print(f"d = {d}")
        print(f"\nClave pública: (e = {e}, n = {n})")
        print(f"Clave privada: (d = {d}, n = {n})")
        
    except ValueError as ve:
        print(f"Error: {ve}")
    except Exception as ex:
        print(f"Ocurrió un error: {ex}")


def es_primo(num):
    """Verifica si un número es primo"""
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    
    # Verificar divisibilidad hasta la raíz cuadrada
    for i in range(3, int(num ** 0.5) + 1, 2):
        if num % i == 0:
            return False
    return True


def gcd(a, b):
    """Calcula el máximo común divisor usando el algoritmo de Euclides"""
    while b != 0:
        a, b = b, a % b
    return a


def mod_inverso(e, phi):
    """
    Calcula el inverso modular de e módulo phi
    usando el algoritmo extendido de Euclides
    """
    def euclides_extendido(a, b):
        if a == 0:
            return b, 0, 1
        gcd_val, x1, y1 = euclides_extendido(b % a, a)
        x = y1 - (b // a) * x1
        y = x1
        return gcd_val, x, y
    
    gcd_val, x, _ = euclides_extendido(e, phi)
    
    if gcd_val != 1:
        raise ValueError("No existe inverso modular")
    
    # Asegurar que el resultado sea positivo
    return (x % phi + phi) % phi


def generar_primos_aleatorios(bits=8):
    """Genera dos números primos aleatorios"""
    def generar_primo(bits):
        while True:
            num = random.randint(2**(bits-1), 2**bits - 1)
            if es_primo(num):
                return num
    
    p = generar_primo(bits)
    q = generar_primo(bits)
    
    # Asegurar que sean diferentes
    while p == q:
        q = generar_primo(bits)
    
    return p, q


def modo_automatico():
    """Genera claves RSA automáticamente"""
    print("\n=== Modo Automático ===")
    bits = int(input("¿Cuántos bits para los primos? (recomendado: 8-16): ") or "8")
    
    p, q = generar_primos_aleatorios(bits)
    n = p * q
    phi_n = (p - 1) * (q - 1)
    
    # Elegir e (comúnmente 65537 o encontrar uno válido)
    e = 65537
    if e >= phi_n or gcd(e, phi_n) != 1:
        # Buscar un e válido
        for e_candidato in range(3, phi_n, 2):
            if gcd(e_candidato, phi_n) == 1:
                e = e_candidato
                break
    
    d = mod_inverso(e, phi_n)
    
    print(f"\nPrimos generados:")
    print(f"p = {p}")
    print(f"q = {q}")
    print(f"n = {n}")
    print(f"φ(n) = {phi_n}")
    print(f"e = {e}")
    print(f"d = {d}")
    print(f"\nClave pública: (e = {e}, n = {n})")
    print(f"Clave privada: (d = {d}, n = {n})")


def main():
    """Función principal"""
    print("=" * 50)
    print("Generador de Claves RSA Manual")
    print("=" * 50)
    
    while True:
        print("\n1. Modo manual (introducir p, q, e)")
        print("2. Modo automático (generar primos)")
        print("3. Salir")
        
        opcion = input("\nSelecciona una opción: ")
        
        if opcion == "1":
            validar_entrada()
        elif opcion == "2":
            modo_automatico()
        elif opcion == "3":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()
