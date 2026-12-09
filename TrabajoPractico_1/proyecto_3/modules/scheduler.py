from ayedfiuner.estructuras.ColaCircular import ColaCircular
from modules.procesos import Procesos
class scheduler:
    def __init__(self, quantum: int, capacidad_cola: int):
        if quantum <= 0 or capacidad_cola <= 0:
            raise ValueError("Quantum o capacidad de cola inválidos")
        self.quantum = quantum
        self.ready_queue = ColaCircular(capacidad_cola)

    def ejecutar(self, procesos: list[Procesos]):
        #Copiamos y ordenamos por tiempo de llegada sin alterar la lista original
        pendientes = sorted(procesos, key=lambda p: p.arrival_time)
        terminados = []
        tiempo_actual = 0
        idx = 0 #índice para recorrer "pendientes" en O(1) sin usar pop(0) que es O(n)
        n = len(pendientes)

        #Primero: Encolamos lo que llegó en t=0
        while idx < n and pendientes[idx].arrival_time <= tiempo_actual:
            self.ready_queue.encolar(pendientes[idx])
            idx += 1

        #Segundo: Ciclo para planificación de procesos
        while not self.ready_queue.esta_vacia() or idx < n:
           #Si la cola se vació pero aún faltan procesos por llegar 
            if self.ready_queue.esta_vacia():
                tiempo_actual = pendientes[idx].arrival_time
                while idx < n and pendientes[idx].arrival_time <= tiempo_actual:
                    self.ready_queue.encolar(pendientes[idx])
                    idx += 1

            proceso_actual = self.ready_queue.desencolar()

            #Ejecutar el mínimo entre lo que falta y el quantum
            tiempo_ejecucion = min(proceso_actual.remaining_time, self.quantum)
            tiempo_actual += tiempo_ejecucion
            proceso_actual.remaining_time -= tiempo_ejecucion

            #Primero: encolar procesos que llegaron durante este intervalo
            while idx < n and pendientes[idx].arrival_time <= tiempo_actual:
                self.ready_queue.encolar(pendientes[idx])
                idx += 1
            #Segundo: Re-encolar el proceso actual si no terminó, o calcular métricas si terminó
            if proceso_actual.remaining_time > 0:
                self.ready_queue.encolar(proceso_actual)
            else:
                proceso_actual.turnaround_time = tiempo_actual - proceso_actual.arrival_time
                proceso_actual.waiting_time = proceso_actual.turnaround_time - proceso_actual.burst_time
                terminados.append(proceso_actual)

        return terminados
    