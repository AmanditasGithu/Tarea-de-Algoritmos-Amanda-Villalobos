#Algoritmo de bubble sort

"""
Funcionamiento: Compara pares de elementos adyacentes y los intercambia. Si estan en el orden incorrecto. Usa dos ciclos anidados.
Entradas: 
list - Elementos a ordenar.
Salidas: 
lista ordenada de menor a mayor.
Restricciones: 
Ninguna en la version iterativa.
"""
#iterativo bubble burbujita
def burbuja_iterativa(lista):
    n = len(lista)
    # Ciclo externo para pasar por toda la lista
    for i in range(n):
        # Ciclo interno para comparar los elementos adyacentes
        for j in range(0, n - i - 1):
            if lista[j] > lista[j + 1]:
                # Intercambiamos los elementos si el de la izquierda es mayor
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
    return lista

"""
Funcionamiento: Realiza una pasada completa de intercambios y luego se llama a si misma con un tamaño reducido (n - 1).
Entradas: 
list - Elementos a ordenar.
int - Tamano de la seleccion a ordenar (None)
Salidas: 
lista ordenada de menor a mayor.
Restricciones: 
Riesgo de limite de recursion con listas de 1000 elementos o mas.
"""

#recursivo bubble burbujita
def burbuja_recursiva(lista, n=None):
    if n is None:
        n = len(lista)
    
    if n == 1:
        return lista #Caso base, si tamano es 1 entonces la lista esta ordenada
    
    for i in range(n - 1):
        if lista[i] > lista[i + 1]:
            lista[i], lista[i + 1] = lista[i + 1], lista[i] #Mueve el mas grande al final

    return burbuja_recursiva(lista, n - 1) #Recursividad, ordena los elementos restantes 



#selection 
"""
Funcionamiento: Busca el elemento mas pequeño en el resto de la lista y lo intercambia con la posicion actual. Usa dos ciclos.
Entradas: 
list - Elementos a ordenar.
Salidas: 
lista ordenada de menor a mayor.
Restricciones: 
Ninguna en iterativa
"""
#Seleccion iterativa
def seleccion_iterativa(lista):
    n = len(lista)
    for i in range(n):
        min_idx = i  # indice del elemento minimo a encontrar
        for j in range(i + 1, n):
            if lista[j] < lista[min_idx]:
                min_idx = j
        lista[i], lista[min_idx] = lista[min_idx], lista[i] #Intercambio el minimo encontrado con el primero elemento desordenado
    return lista

#seleccion recursiva
"""
Funcionamiento: Encuentra el minimo de la lista actual, lo pone al inicio y hace una llamada recursiva para el resto de la lista (i + 1).
Entradas: 
list - Elementos a ordenar.
int - Posicion actual desde donde se busca el minimo (inicia en 0).
Salidas: 
lista ordenada de menor a mayor.
Restricciones: 
Limite recursivo
"""
def seleccion_recursiva(lista, i=0):
    n = len(lista)
    if i >= n - 1: #Caso base. Si se llega al penultimo elemento la lista ya esta lista
        return lista
    min_idx = i
    for j in range(i + 1, n): #Ahora busco el minimo de la lista desde posicion i en adelante        
        if lista[j] < lista[min_idx]:
            min_idx = j
    lista[i], lista[min_idx] = lista[min_idx], lista[i] #intercambio
    return seleccion_recursiva(lista, i + 1) #recursividad. Ordena el resto de la lista incrementando i


#Ultra mega quicksort

#quicksort iterativo
"""
Funcionamiento: Simula las llamadas recursivas usando una pila manual para guardar los indices de los sub-arreglos a ordenar.
Entradas: 
list - Elementos a ordenar.
Salidas: 
lista ordenada de menor a mayor.
Restricciones: 
"""
def quicksort_iterativo(lista):
    pila = [(0, len(lista) - 1)] #creo una variable de pila para guardar los rangos

    while pila:
        inicio, fin = pila.pop()
        if inicio >= fin:
            continue
        pivote = lista[fin] #elige el ultimo elemento al cual llamamos pivote
        i = inicio - 1
        
        for j in range(inicio, fin):#parto la lista alrededor del pivota
            if lista[j] <= pivote:
                i += 1
                lista[i], lista[j] = lista[j], lista[i]
        
        lista[i + 1], lista[fin] = lista[fin], lista[i + 1]
        pivote_idx = i + 1
        pila.append((inicio, pivote_idx - 1))
        pila.append((pivote_idx + 1, fin))
    return lista


#quicksort recursivo
"""
Funcionamiento: Elige un pivote, crea sublistas de menores y mayores usando comprension de listas y se llama recursivamente.
Entradas: 
list - Elementos a ordenar.
Salidas: 
lista ordenada de menor a mayor.
Restricciones: 
"""
def quicksort_recursivo(lista):
    if len(lista) <= 1: #caso base
        return lista
    else:
        pivote = lista[0]
        menores = [x for x in lista[1:] if x <= pivote]
        mayores = [x for x in lista[1:] if x > pivote]

        return quicksort_recursivo(menores) + [pivote] + quicksort_recursivo(mayores) #recursividad
####################################
#Bloque para pruebas
##################################

# --- Sección de Pruebas Temporales ---
# --- Sección de Pruebas Temporales ---
if __name__ == "__main__":
    lista_prueba = [19, 1, 8, 45, 99, 12, 0]
    
    print("--- Probando Quick Sort ---")
    print(f"Original:  {lista_prueba}")
    print(f"Iterativo: {quicksort_iterativo(lista_prueba.copy())}")
    print(f"Recursivo: {quicksort_recursivo(lista_prueba.copy())}")