def ordenamiento_burbuja(lista):
    n = len(lista)
    
    for i in range(n):
        
        for j in range(0, n - i - 1):
            
            if lista[j] > lista[j + 1]:
                
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista


mi_lista = [64, 34, 25, 12, 22, 11, 90]
lista_ordenada = ordenamiento_burbuja(mi_lista.copy()) 
print(f"Lista original (Burbuja): {mi_lista}")
print(f"Lista ordenada (Burbuja): {lista_ordenada}")