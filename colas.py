# -*- coding: utf-8 -*-
# Parte B — Colas
from collections import deque
import heapq

# 3: Simulación de turnos con cola
def simulacion_turnos(clientes):
    # clientes: lista con nombres o números de clientes
    # encolar y desencolar con deque
    cola = deque()

    for cliente in clientes:
        cola.append(cliente)
        print(f"Llega: {cliente}")

    print("\nAtendiendo clientes...\n")

    while cola:
        cliente = cola.popleft()
        print(f"Se atiende: {cliente}")

# 4: Cola de prioridad de tareas con heapq
def cola_prioridad(tareas):
    # tareas: lista de tuplas (prioridad, tarea)
    # usar heapq para atender en orden de prioridad
    heap = []

    for tarea in tareas:
        heapq.heappush(heap, tarea)
        print(f"Se agrega: {tarea}")

    print("\nAtendiendo tareas por prioridad...\n")

    while heap:
        prioridad, tarea = heapq.heappop(heap)
        print(f"Se atiende: {tarea} con prioridad {prioridad}")

if __name__ == "__main__":
    print("== Colas ==")
    print("Simulación de turnos:")
    simulacion_turnos(["Cliente1", "Cliente2", "Cliente3"])

    print("\nCola de prioridad:")
    cola_prioridad([(2,"tarea media"), (1,"tarea alta"), (3,"tarea baja")])
