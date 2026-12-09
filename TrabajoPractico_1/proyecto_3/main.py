from pathlib import Path
from random import randint
from time import perf_counter

import matplotlib.pyplot as plt

from modules.ordenamiento_residuo import radixsort
from modules.ordenamiento_burbuja import burbuja
from modules.ordenamiento_rapido import quicksort


#generar 6 listas de (500, 1000, 1500, 2000, 2500, 3000) elementos aleatorios
def generar_listas():
    listas = []
    for i in range(6):
        lista = [randint(0, 10000) for _ in range((i + 1) * 500)]
        listas.append(lista)
    return listas

#medir el tiempo de ejecución de cada algoritmo de ordenamiento y graficar las cruvas con eje x la cantidad de datos y y el tiempo de ejecución
def medir_tiempos(listas):
    tiempos_burbuja = []
    tiempos_quick = []
    tiempos_radix = []
    tiempos_sorted = []

    for lista in listas:
        #medir tiempo de burbuja
        entrada = lista.copy()
        inicio = perf_counter()
        burbuja(entrada)
        fin = perf_counter()
        tiempos_burbuja.append((fin - inicio) * 1000)

        #medir tiempo de quicksort
        entrada = lista.copy()
        inicio = perf_counter()
        quicksort(entrada)
        fin = perf_counter()
        tiempos_quick.append((fin - inicio) * 1000)

        #medir tiempo de radixsort
        entrada = lista.copy()
        inicio = perf_counter()
        radixsort(entrada)
        fin = perf_counter()
        tiempos_radix.append((fin - inicio) * 1000)

        #medir tiempo del ordenamiento integrado de Python
        entrada = lista.copy()
        inicio = perf_counter()
        sorted(entrada)
        fin = perf_counter()
        tiempos_sorted.append((fin - inicio) * 1000)

    return tiempos_burbuja, tiempos_quick, tiempos_radix, tiempos_sorted

#graficar los tiempos de ejecución de cada algoritmo de ordenamiento
def graficar_tiempos(tiempos_burbuja, tiempos_quick, tiempos_radix, tiempos_sorted, listas):
        plt.plot([len(lista) for lista in listas], tiempos_burbuja, label='Burbuja')
        plt.plot([len(lista) for lista in listas], tiempos_quick, label='Quicksort')
        plt.plot([len(lista) for lista in listas], tiempos_radix, label='Radixsort')
        plt.plot([len(lista) for lista in listas], tiempos_sorted, label='sorted() de Python')
        plt.xlabel('Cantidad de datos')
        plt.ylabel('Tiempo de ejecución (ms)')
        plt.title('Comparación de algoritmos de ordenamiento')
        plt.legend()
        plt.grid()
        plt.savefig(Path(__file__).parent / 'tiempos.png')
        plt.show()

if __name__ == "__main__":
    listas = generar_listas()
    tiempos_burbuja, tiempos_quick, tiempos_radix, tiempos_sorted = medir_tiempos(listas)
    graficar_tiempos(tiempos_burbuja, tiempos_quick, tiempos_radix, tiempos_sorted, listas)

    tiempos_por_algoritmo = {
        "Burbuja": tiempos_burbuja,
        "Quicksort": tiempos_quick,
        "Radixsort": tiempos_radix,
        "sorted() de Python": tiempos_sorted,
    }
    print("\nTiempo total acumulado para todos los tamaños:")
    for nombre, tiempos in tiempos_por_algoritmo.items():
        print(f"{nombre}: {sum(tiempos):.3f} ms")

