def quicksort(lista_a_ordenar):
    if len(lista_a_ordenar) <= 1:
        return lista_a_ordenar

    pivot = lista_a_ordenar[0]
    menores = [x for x in lista_a_ordenar[1:] if x <= pivot]
    mayores = [x for x in lista_a_ordenar[1:] if x > pivot]
    return quicksort(menores) + [pivot] + quicksort(mayores)