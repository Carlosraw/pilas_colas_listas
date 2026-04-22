# -*- coding: utf-8 -*-
# Parte A — Pilas

# 1: Validación de paréntesis con pila
def balanceado(exp):
    # implementar usando una pila (lista en Python)
    pila = []
    pares = {')': '(', ']': '[', '}': '{'}

    for char in exp:
        if char in "([{":
            pila.append(char)
        elif char in ")]}":
            if not pila:
                return False
            if pila[-1] != pares[char]:
                return False
            pila.pop()
    
    return len(pila) == 0

# 2: Conversión de decimal a binario usando pila
def decimal_a_binario(n):
    # implementar usando una pila
    if n == 0:
        return "0"
    
    pila = []

    while n > 0:
        residuo = n % 2
        pila.append(residuo)
        n = n // 2
    
    binario = ""
    while pila:
        binario += str(pila.pop())
    
    return binario


if __name__ == "__main__":
    print("== Pilas ==")
    print("Paréntesis balanceados:")
    print(balanceado("(a+b)*[c-d]"))   # True
    print(balanceado("(a+b*[c-d]"))    # False

    print("\nDecimal a binario:")
    print(decimal_a_binario(13))  # 1101
