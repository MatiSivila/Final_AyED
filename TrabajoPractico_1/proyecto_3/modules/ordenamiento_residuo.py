def radixsort(lista_a_ordenar):
    if len(lista_a_ordenar) == 0:
        raise ValueError("La lista está vacía")
    elif len(lista_a_ordenar) == 1:
        return lista_a_ordenar
    else:
        max_num = max(lista_a_ordenar)
        exp = 1
        while max_num // exp > 0:
            counting_sort(lista_a_ordenar, exp)
            exp *= 10
        return lista_a_ordenar

def counting_sort(lista_a_ordenar, exp):
    n = len(lista_a_ordenar)
    output = [0] * n
    count = [0] * 10

    for i in range(n):
        index = (lista_a_ordenar[i] // exp) % 10
        count[index] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for i in range(n - 1, -1, -1):
        index = (lista_a_ordenar[i] // exp) % 10
        output[count[index] - 1] = lista_a_ordenar[i]
        count[index] -= 1

    for i in range(n):
        lista_a_ordenar[i] = output[i]

    