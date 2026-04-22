# -*- coding: utf-8 -*-
# Parte C — Listas Enlazadas

# Nodo para lista simple
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# 5: Lista enlazada simple
class LinkedList:
    def __init__(self):
        self.head = None

    def insert_front(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def traverse(self):
        # recorrer la lista e imprimir
        temp = self.head
        
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")
        

# Nodo para lista doblemente enlazada
class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

# 6: Lista doblemente enlazada
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_front(self, data):
        new_node = DNode(data)

        if self.head is not None:
            self.head.prev = new_node
            new_node.next = self.head
            
        self.head = new_node

    def insert_end(self, data):
        new_node = DNode(data)

        if self.head is None:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    def traverse_forward(self):
        # recorrer hacia adelante
        temp = self.head

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")

    def traverse_backward(self):
        # recorrer hacia atrás
        temp = self.head

        if temp is None:
            return
        
        while temp.next:
            temp = temp.next

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.prev
        
        print("None")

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
