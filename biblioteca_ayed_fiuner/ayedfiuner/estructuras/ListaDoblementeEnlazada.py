class Nodo:
    def __init__(self, dato_inicial):
        self.dato = dato_inicial
        self.siguiente = None
        self.anterior = None

class ListaDobleEnlazada:
    def __init__(self):
        self._cabeza = None
        self._cola = None
        self.tamano = 0

    def esta_vacia(self):
        return self._cabeza is None

    def agregar_al_inicio(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.esta_vacia():
            self._cabeza = nuevo_nodo
            self._cola = nuevo_nodo
        else:
            nuevo_nodo.siguiente = self._cabeza
            self._cabeza.anterior = nuevo_nodo
            self._cabeza = nuevo_nodo
        self.tamano += 1

    def agregar_al_final(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.esta_vacia():
            self._cabeza = nuevo_nodo
            self._cola = nuevo_nodo
        else:
            nuevo_nodo.anterior = self._cola
            self._cola.siguiente = nuevo_nodo
            self._cola = nuevo_nodo
        self.tamano += 1

    def insertar_en_posicion(self, dato, posicion):
        if posicion < 0 or posicion > self.tamano:
            raise IndexError("Posición fuera de rango")
        if posicion == 0:
            self.agregar_al_inicio(dato)
        elif posicion == self.tamano:
            self.agregar_al_final(dato)
        else:
            nuevo_nodo = Nodo(dato)
            actual = self._cabeza
            for _ in range(posicion):
                actual = actual.siguiente
            nuevo_nodo.anterior = actual.anterior
            nuevo_nodo.siguiente = actual
            actual.anterior.siguiente = nuevo_nodo
            actual.anterior = nuevo_nodo
            self.tamano += 1

    def insertar(self, dato, posicion):
        self.insertar_en_posicion(dato, posicion)

    def extraer(self, posicion=None):
        if posicion is None:
            posicion = self.tamano - 1
        elif posicion == -1 and self.tamano > 0:
            posicion = self.tamano - 1
        if posicion < 0 or posicion >= self.tamano:
            raise IndexError("Posición fuera de rango")
        if posicion == 0:
            mostrar = self._cabeza.dato
            self._cabeza = self._cabeza.siguiente
            if self._cabeza is None:
                self._cola = None
            else:
                self._cabeza.anterior = None
            self.tamano -= 1    
            return mostrar
        elif posicion == self.tamano - 1:
            mostrar = self._cola.dato
            self._cola = self._cola.anterior
            self._cola.siguiente = None
            self.tamano -= 1
            return mostrar
        else:
            actual = self._cabeza
            for _ in range(posicion):
                actual = actual.siguiente
            actual.anterior.siguiente = actual.siguiente
            actual.siguiente.anterior = actual.anterior
            self.tamano -= 1
            return actual.dato

    def copiar(self):
        nueva_lista = ListaDobleEnlazada()
        actual = self._cabeza
        while actual is not None:
            nueva_lista.agregar_al_final(actual.dato)
            actual = actual.siguiente
        return nueva_lista

    def invertir(self):
        actual = self._cabeza
        while actual is not None:
            actual.siguiente, actual.anterior = actual.anterior, actual.siguiente
            actual = actual.anterior
        self._cabeza, self._cola = self._cola, self._cabeza

    def concatenar(self, otra_lista):
        if not isinstance(otra_lista, ListaDobleEnlazada):
            raise TypeError("Solo se pueden concatenar listas doblemente enlazadas")
        if otra_lista.esta_vacia():
            return
        otra_lista = otra_lista.copiar()
        if self.esta_vacia():
            self._cabeza = otra_lista._cabeza
            self._cola = otra_lista._cola
        else:
            self._cola.siguiente = otra_lista._cabeza
            otra_lista._cabeza.anterior = self._cola
            self._cola = otra_lista._cola
        self.tamano += otra_lista.tamano

    def __len__(self):
        return self.tamano

    def __add__(self, otra_lista):
        nueva_lista = self.copiar()
        nueva_lista.concatenar(otra_lista)
        return nueva_lista

    def __iter__(self):
        actual = self._cabeza
        for _ in range(self.tamano):
            yield actual.dato
            actual = actual.siguiente

    @property
    def cabeza(self):
        return self._cabeza
   
    @property
    def cola(self):
        return self._cola
