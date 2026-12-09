def burbuja(Lista_a_ordenar):
    n = len(Lista_a_ordenar)
    if n <= 1:
        return Lista_a_ordenar
    elif n == 0:
        raise ValueError("La lista está vacía")
    else:
        for i in range(n):
            for j in range(0, n-i-1):
                if Lista_a_ordenar[j] > Lista_a_ordenar[j+1]:
                    Lista_a_ordenar[j], Lista_a_ordenar[j+1] = Lista_a_ordenar[j+1], Lista_a_ordenar[j]
        return Lista_a_ordenar

