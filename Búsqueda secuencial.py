#Búsqueda secuencial
"""Esta funcion recorre la lista de inicio a fin usando for
Entradas: 
list - lista de elementos para buscar
elemento -Lo que estoy buscando
Salidas:
indice - indice del elemento si lo encuentro, -1 en caso de que no
Restricciones: 
Ninguna ya que funciona en listas ordenadas y desordenadas"""


def busqueda_secuencial_iterativa(lista,elemento): #for 
    for i in range(len(lista)): #Recorre la lista
        if lista [i]==elemento:
            return i #Si encuentra el elemento da a reconocer su posicion
    return-1 #Si no lo encuentro retorno -1

"""Esta funcion revisa el elemento en indice (i). En caso de no ser el que busco se llama a si misma incrementando el indice en 1.
Entradas: 
list - lista de elementos para buscar
elemento -Lo que estoy buscando (inicia en 0)
Salidas:
i - indice del elemento si lo encuentro, -1 en caso de que no
Restricciones: 
Es probable que llegue al limite de recursion por ser la lista muy grande"""


def busqueda_secuencial_recursiva(lista,elemento, indice):
    if indice>= len (lista): #si se recorre toda la lista es porque no se encontro, el indice es mas grande
        return -1
    if lista [indice]==elemento: #si encuentro el elemento en el indice actual
        return indice
    return busqueda_secuencial_recursiva(lista, elemento, indice +1) #recursividad cola


###BUSQUEDA BINARIA####

"""Esta funcion civide la lista ordenada a la mitad con cada iteracion, parte de dos puntos en la lista
list - lista de elementos para buscar. En este caso esta ordenada
elemento -Lo que estoy buscando (inicia en 0)
Salidas:
i - indice del elemento si lo encuentro, -1 en caso de que no
Restricciones: 
Ordenada de forma ascendente"""

def busqueda_binaria_iterativa (lista, elemento):
    izquierda = 0
    derecha = len(lista)-1
    while izquierda<= derecha:
        medio = (izquierda+derecha)//2 #Busco el punto exacto
        if lista[medio]==elemento:
            return medio #elemento encontrado
        elif lista[medio]<elemento:
            izquierda=medio+1 #si el elemento es mayor se decarta la mitad izquierda
        else:
            derecha = medio-1 #si el elemento es menor se descatra la mitad derecha
    return -1 #si ambos puntos se intersecan entonces el elemento ya no existe
        
            
"""Esta funcion civide la lista ordenada a la mitad usando recursividad, a su vez modifica los puntos de izquierda y derecha
list - lista de elementos para buscar. En este caso esta ordenada
elemento -Lo que estoy buscando (inicia en 0)
izquierda: limite inferior al rango en busqueda (inicia en 0)
derecha: limite superior al rango busqueda (inicia en len(lista)-1)
Salidas:
i - indice del elemento si lo encuentro, -1 en caso de que no
Restricciones: 
Ordenada de forma ascendente
En recursion las listas pueden llegar al numero limite de elementos en listas
"""

def busqueda_binaria_recursiva(lista, elemento, izquierda, derecha):
    if izquierda > derecha:
        return -1 #El rango de busqueda no se encontro
    
    medio = (izquierda + derecha) // 2 #mitad de la lista

    if lista[medio] == elemento: #el elemento se encuentra en el punto medio
        return medio
        
    if lista[medio] < elemento:
        return busqueda_binaria_recursiva(lista, elemento, medio + 1, derecha) #Se busca en la mitad derecha
    else:
        return busqueda_binaria_recursiva(lista, elemento, izquierda, medio - 1) #Se busca en la mitad izquierda
    

####################################
#Bloque para pruebas
##################################
if __name__ == "__main__":
    lista_ordenada = [2, 8, 10, 34, 45, 99]
    objetivo = 34
    
    print("\n--- PROBANDO BUSQUEDAS ---")
    print(f"Lista de prueba: {lista_ordenada}")
    print(f"Buscando el numero: {objetivo}\n")
    
    # Pruebas Secuenciales
    print(f"Secuencial Iterativa (indice): {busqueda_secuencial_iterativa(lista_ordenada, objetivo)}")
    print(f"Secuencial Recursiva (indice): {busqueda_secuencial_recursiva(lista_ordenada, objetivo, 0)}")
    
    # Pruebas Binarias
    print(f"Binaria Iterativa (indice): {busqueda_binaria_iterativa(lista_ordenada, objetivo)}")
    print(f"Binaria Recursiva (indice): {busqueda_binaria_recursiva(lista_ordenada, objetivo, 0, len(lista_ordenada) - 1)}")