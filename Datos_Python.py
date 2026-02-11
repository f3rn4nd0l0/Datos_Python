#1.-Listas enlazadas:
#Recorrido del nodo
#Definir el nodo en una lista
class Nodos:
  def __init__(self, data): #Constructor que se ejecuta al crear un nuevo nodo
    self.data = data #Guarda el valor
    self.next = None #Referencia al siguiente nodo

#Recorre la lista
def traverseAndPrint(head):
  currentNode = head #Empieza en el nodo inical
  while currentNode: #Sigue corriendo mientras el nodo no sea none
    print(currentNode.data, end=" -> ") #Imprime el valor actual
    currentNode = currentNode.next #Se mueve al siguiente nodo
  print("null") #Imprime null cuando llegue al final de la lista

#Creacion de los nodos
nodos1 = Nodos(7)
nodos2 = Nodos(11)
nodos3 = Nodos(3)
nodos4 = Nodos(2)
nodos5 = Nodos(9)

#Enlazando los nodos
nodos1.next = nodos2
nodos2.next = nodos3
nodos3.next = nodos4
nodos4.next = nodos5

#Imprime la lista
traverseAndPrint(nodos1)

#Encontrar el valor más bajo en la lista
#Definir el nodod en una lista
class Node:
  def __init__(self, data):
    self.data = data #El valor que guarda
    self.next = None #Referencia al siguiente nodo

def findLowestValue(head): #Recibe un head que es el primer nodod de la lista, su ibjetivo es encontrar el valor más pequelo
  minValue = head.data #Se inicializa en el minimo porque se asume eso
  currentNode = head.next #Se empieza en el segundo nodo porque el primero se inicializo
  while currentNode: #Recorre la lista
    if currentNode.data < minValue: #Si el nodo actual es menor se actualiza el minomo
      minValue = currentNode.data
    currentNode = currentNode.next #Se sigue moviendo
  return minValue #Devuelve el valor mas pequeño

#Se crean los nodos
node1 = Node(7)
node2 = Node(11)
node3 = Node(3)
node4 = Node(2)
node5 = Node(9)

#Se enlazan los nodos
node1.next = node2
node2.next = node3
node3.next = node4
node4.next = node5

#Llama la funcion y se empieza a ejecutar desde el nodo 1
print("El valor más bajo es:", findLowestValue(node1))


#Eliminar un nodo especifico:
#Definir el nodod en una lista
class Node1:
  def __init__(self, data):
    self.data = data #El valor que guarda
    self.next = None #Referencia al siguiente nodo

def traverseAndPrint(head): #Funcion para recorrer e imprimir la lista empezando en el primer nodo
  currentNode = head #ariable para recorrer la lista
  while currentNode: #Se recorre si no es none
    print(currentNode.data, end=" -> ") #Imprime el valor del nodo actual
    currentNode = currentNode.next #Avanza al siguiente nodo
  print("null") #El final de la lista

def deleteSpecificNode(head, nodeToDelete): #Recibe la cabeza de la lista y el nodo a eliminar, para luego devolver la nueva cabeza de la lista
  if head == nodeToDelete: #Si el nodo que se debe de borrar es el primero, la nueva cabeza será el segundo
    return head.next

#Si el nodo a borrar no es la cabeza se empieza a recorrer empezando en la cabeza
  currentNode = head
  while currentNode.next and currentNode.next != nodeToDelete:
    currentNode = currentNode.next #El ciclo sigue hasta encontrar el nodo anterior que se quiere borrar o al llegar a la lista

  if currentNode.next is None: #Si no se encuentra el nodo, la lista sigue igual
    return head

  currentNode.next = currentNode.next.next #Al eliminar, el nodo anterior ahora apunta al nodo siguiente del eliminado.

  return head

#Crecion de nodos
nodo1 = Node1(7)
nodo2 = Node1(11)
nodo3 = Node1(3)
nodo4 = Node1(2)
nodo5 = Node1(9)

#Se enlazan los nodos
nodo1.next = nodo2
nodo2.next = nodo3
nodo3.next = nodo4
nodo4.next = nodo5

#Primero se muestra la lista antes de eliminarla
print("Before deletion:")
traverseAndPrint(nodo1)

# Elimina el nodo, en este caso el nodo4
nodo1 = deleteSpecificNode(nodo1, nodo4)

print("\nAfter deletion:")
traverseAndPrint(nodo1)



#2.-Pilas: 
#Creacion de la lista (Las pilas son un LIFO) last in, first out
stack = []

#Push
#Se agregan los elementos en la lista
stack.append("si")
stack.append("no")
stack.append("talvez")

#Pop
#Muestra el ultimo valor y lo elimina
PopStack = stack.pop()
print("Pop: ", PopStack)



#Peek
#Muestra el ultimo elemento sin eliminarlo
Peek = stack[-1] #Se utiliza -1 porque en python siempre será el ultimo elemento sin importar el tamaño
print("Peek: ", Peek)

print("Resultado: ", stack)

#3.-Colas: 

#Creacion de la lista (aclarar que las colas son un FIFO)
queue = []

# Enqueue
#Agerga los elementos 
queue.append('A')
queue.append('B')
queue.append('C')
print("Queue: ", queue)

# Dequeue
#Elimina el elemento que esta en la posicion 0
element = queue.pop(0)
print("Dequeue: ", element)

# Peek o Front
#Muestra el resultado sin borrarlo
frontElement = queue[0]
print("Peek: ", frontElement)

#Resultado final de la lista
print("Resultado", queue)