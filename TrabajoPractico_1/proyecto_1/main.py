from modules.procesos import Procesos
from modules.scheduler import scheduler

def mostrar_tabla(procesos: list[Procesos]) -> None:
    print(f"{'ProcessID':<12}{'ArrivalTime':<14}{'BurstTime':<12}{'TurnaroundTime':<17}{'WaitingTime':<12}")
    for p in procesos:
        print(f"{p.pid:<12}{p.arrival_time:<14}{p.burst_time:<12}{p.turnaround_time:<17}{p.waiting_time:<12}")

if __name__ == "__main__":
    # Carga de procesos de prueba según la consigna
    procesos_prueba = [
        Procesos("P1", 0, 5),
        Procesos("P2", 2, 3),
        Procesos("P3", 3, 1),
        Procesos("P4", 5, 2),
        Procesos("P5", 6, 5),
        Procesos("P6", 8, 4),
    ]

    planificador = scheduler(quantum=2, capacidad_cola=10)
    planificador.ejecutar(procesos_prueba)

    # Como 'procesos_prueba' guarda referencias a los mismos objetos,
    # sus métricas ya están actualizadas y respetan el orden P1..P6
    mostrar_tabla(procesos_prueba)

    