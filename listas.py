# -*- coding: utf-8 -*-
# Parte C — Listas Enlazadas

# Nodo para lista simple
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# TODO 5: Lista enlazada simple
class LinkedList:
    def __init__(self):
        self.head = None

    def insert_front(self, data):
        # TODO: implementar
        pass

    def insert_end(self, data):
        # TODO: implementar
        pass

    def traverse(self):
        # TODO: recorrer la lista e imprimir
        pass

# Nodo para lista doblemente enlazada
class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

# TODO 6: Lista doblemente enlazada
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_front(self, data):
        # TODO: implementar
        pass

    def insert_end(self, data):
        # TODO: implementar
        pass

    def traverse_forward(self):
        # TODO: recorrer hacia adelante
        pass

    def traverse_backward(self):
        # TODO: recorrer hacia atrás
        pass

if __name__ == "__main__":
    print("== Listas Enlazadas ==")

    print("\nLista simple:")
    l = LinkedList()
    l.insert_front(10)
    l.insert_end(20)
    l.traverse()

    print("\nLista doblemente enlazada:")
    dl = DoublyLinkedList()
    dl.insert_front(1)
    dl.insert_end(2)
    dl.insert_end(3)
    dl.traverse_forward()
    dl.traverse_backward()
