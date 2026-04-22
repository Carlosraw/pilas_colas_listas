# Pilas, colas y listas en Python

Este proyecto contiene ejercicios de tres estructuras de datos:

* Pilas (Stacks)
* Colas (Queues)
* Listas Enlazadas (Linked Lists)

---

# Parte A - Pilas

Una **pila** funciona con el principio:

> **LIFO (Last In, First Out)**
> El último en entrar es el primero en salir.

---

## 1. Validación de paréntesis

Función: `balanceado(exp)`

Verifica si los paréntesis, corchetes y llaves están correctamente balanceados.

* Cuando encuentra un símbolo de apertura `(`, `[`, `{`  lo guarda en una pila.
* Cuando encuentra uno de cierre `)`, `]`, `}`:

  * Verifica si coincide con el último que se guardó.
* Si todo coincide y la pila queda vacía entonces está balanceado.

### Ejemplo:

```python
balanceado("(a+b)*[c-d]")  # True
balanceado("(a+b*[c-d]")   # False
```

---

## 2. Decimal a binario

Función: `decimal_a_binario(n)`

Convierte un número decimal a binario usando una pila.

* Divide el número entre 2 repetidamente.
* Guarda los residuos (0 o 1) en una pila.
* Luego los saca en orden inverso para formar el número binario.

### Ejemplo:

```python
decimal_a_binario(13)  # 1101
```

---

# Parte B - Colas

Una **cola** funciona con el principio:

> **FIFO (First In, First Out)**
> El primero en entrar es el primero en salir.

---

## 3. Simulación de turnos

Función: `simulacion_turnos(clientes)`

Simula una fila de atención de clientes.

* Usa `deque` para manejar la cola.
* Los clientes se agregan con `append()`.
* Se atienden en orden con `popleft()`.

### Ejemplo:

```python
simulacion_turnos(["Cliente1", "Cliente2", "Cliente3"])
```

---

## 4. Cola de prioridad

Función: `cola_prioridad(tareas)`

Atiende tareas según su prioridad.

* Usa `heapq` para crear una cola de prioridad.
* Las tareas tienen la forma: `(prioridad, tarea)`
* La menor prioridad numérica se atiende primero.

### Ejemplo:

```python
cola_prioridad([(2,"media"), (1,"alta"), (3,"baja")])
```

---

# Parte C - Listas Enlazadas

Una lista enlazada es una estructura donde cada elemento (nodo) apunta al siguiente.

---

## 5. Lista enlazada simple

Clase: `LinkedList`

* Cada nodo tiene:

  * `data`: valor
  * `next`: siguiente nodo
* Solo se puede recorrer hacia adelante.

### Métodos:

* `insert_front(data)`: inserta al inicio
* `insert_end(data)`: inserta al final
* `traverse()`: recorre e imprime la lista

### Ejemplo:

```python
l = LinkedList()
l.insert_front(10)
l.insert_end(20)
l.traverse()  # 10 -> 20 -> None
```

---

## 6. Lista doblemente enlazada

Clase: `DoublyLinkedList`

* Cada nodo tiene:

  * `data`
  * `next`: siguiente
  * `prev`: anterior
* Se puede recorrer en ambas direcciones.

### Métodos:

* `insert_front(data)`: inserta al inicio
* `insert_end(data)`: inserta al final
* `traverse_forward()`: recorre hacia adelante
* `traverse_backward()`: recorre hacia atrás

### Ejemplo:

```python
dl = DoublyLinkedList()
dl.insert_front(1)
dl.insert_end(2)
dl.insert_end(3)

dl.traverse_forward()   # 1 <-> 2 <-> 3
dl.traverse_backward()  # 3 <-> 2 <-> 1
```


