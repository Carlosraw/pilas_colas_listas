# -*- coding: utf-8 -*-
# Parte A — Pilas

# TODO 1: Validación de paréntesis con pila
def balanceado(exp):
    # TODO: implementar usando una pila (lista en Python)
    pass

# TODO 2: Conversión de decimal a binario usando pila
def decimal_a_binario(n):
    # TODO: implementar usando una pila
    pass

if __name__ == "__main__":
    print("== Pilas ==")
    print("Paréntesis balanceados:")
    print(balanceado("(a+b)*[c-d]"))   # True
    print(balanceado("(a+b*[c-d]"))    # False

    print("\nDecimal a binario:")
    print(decimal_a_binario(13))  # 1101
