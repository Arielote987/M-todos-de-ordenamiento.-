def ordenamiento_por_seleccion_descendente(lista):
    n = len(lista)
    
    for i in range(n):
        
        indice_maximo = i
        for j in range(i + 1, n):
           
            if lista[j] > lista[indice_maximo]:
                indice_maximo = j
        
        
        lista[i], lista[indice_maximo] = lista[indice_maximo], lista[i]
    return lista

o
numeros_decimales = [3.14, 1.05, 9.99, 2.71, 0.55]
decimales_ordenados = ordenamiento_por_seleccion_descendente(numeros_decimales.copy())
print(f"Lista original (Selección): {numeros_decimales}")
print(f"Lista ordenada (Selección, Descendente): {decimales_ordenados}")