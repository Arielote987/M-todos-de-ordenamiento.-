def ordenamiento_por_insercion(lista):
    
    for i in range(1, len(lista)):
        clave = lista[i]
        
        j = i - 1
        while j >= 0 and clave < lista[j]:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = clave
    return lista


nombres = ["Sofía", "Carlos", "Ana", "David", "Beatriz"]
nombres_ordenados = ordenamiento_por_insercion(nombres.copy())
print(f"Lista original (Inserción): {nombres}")
print(f"Lista ordenada (Inserción): {nombres_ordenados}")