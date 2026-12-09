class Procesos:
    def __init__(self, pid: str, arrival_time: int, burst_time: int):
        if arrival_time < 0 or burst_time <= 0:
            raise ValueError("Tiempo de llegada o duración inválidos")
        self.pid = pid
        self.arrival_time = arrival_time
        self.burst_time = burst_time
        self.remaining_time = burst_time
        self.waiting_time = 0
        self.turnaround_time = 0