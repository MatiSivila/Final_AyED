class ColaCircular:
    """Clase que representa una cola circular utilizando un arreglo de tamaño fijo."""
    def __init__(self, tamano):
        #Se reserva el espacio de memoria para la cola circular
        if not isinstance(tamano, int) or tamano <= 0:
            raise Exception("El tamaño de la cola debe ser un entero positivo.")
        self.capacidad = tamano
        self.cola = [None] * tamano

        #Punteros para el primer y último elemento de la cola
        self.head = -1
        self.tail = -1

    def esta_llena(self): #tiene que devolver un valor booleano
        """Verifica si la cola circular está llena."""
        return (self.tail + 1) % self.capacidad == self.head

    def esta_vacia(self): #tiene que devolver un valor booleano
        """Verifica si la cola circular está vacía."""
        return self.head == -1

    def encolar(self, item):
        """Agrega un elemento al final de la cola, si hay lugar disponible, sino devuelve una excepción y debe seguir el orden O(1)"""
        if self.esta_llena():
            raise Exception("La cola está llena")
        if self.esta_vacia():
            self.head = 0
        self.tail = (self.tail + 1) % self.capacidad
        self.cola[self.tail] = item
        
    def desencolar(self):
        #Al desencolar guardar el head antes de incrementarlo y eliminar el contenido del elemento desencolado ( = None).
        """Elimina y devuelve el elemento al frente de la cola, si hay elementos disponibles, sino devuelve una excepción y debe seguir el orden O(1)"""
        if self.esta_vacia():
            raise Exception("La cola está vacía")
        item = self.cola[self.head]
        self.cola[self.head] = None  # Eliminar el contenido del elemento desencolado
        if self.head == self.tail:
            self.head = -1
            self.tail = -1
        else:
            self.head = (self.head + 1) % self.capacidad
        return item
    

    def vaciar(self):
        """Vacía la cola circular."""
        self.head = -1
        self.tail = -1
        self.cola = [None] * self.capacidad