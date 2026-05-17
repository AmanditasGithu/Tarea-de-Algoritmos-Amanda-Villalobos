import time
import random
busqueda = __import__("Búsqueda secuencial")
busqueda_secuencial_iterativa = busqueda.busqueda_secuencial_iterativa
busqueda_secuencial_recursiva = busqueda.busqueda_secuencial_recursiva
busqueda_binaria_iterativa = busqueda.busqueda_binaria_iterativa
busqueda_binaria_recursiva = busqueda.busqueda_binaria_recursiva
import sys
sys.setrecursionlimit(20000)

tamanos =[10,100,1000,10000]#Tamanos que me dice la tarea

print("Ejecuntando purebas de busqueda lineal")

print ('/n>>> Caso: lista ordenada')
for n in tamanos:
    lista_ordenada = list(range(n))
    objetivo=n-1 #Caso maximo, ultimo elemento

    #medir iterativo
    ini = time.perf_counter() #funcion que me dieron para medir tiempos
    busqueda_secuencial_iterativa (lista_ordenada, objetivo)
    fin =time.perf_counter()
    t_iterativo=fin - ini

    #medir recursivo
    ini = time.perf_counter()
    busqueda_secuencial_recursiva(lista_ordenada, objetivo, 0)
    fin = time.perf_counter()
    t_recursivo = fin - ini

    print(f"Tamaño {n:5} elementos -> Iterativo: {t_iterativo:.8f} seg | Recursivo: {t_recursivo:.8f} seg")

print ('/n>>> Caso: lista desordenada')
for n in tamanos:
    lista_desordenada = list(range(n))
    random.shuffle(lista_desordenada) #Desordeno de forma aleatoria
    objetivo= -5 #En este caso puse un numero que no existe para poner al algoritmo a buscar toda la lista

    #bloque para medir mi iterativo
    ini = time.perf_counter()
    busqueda_secuencial_iterativa(lista_desordenada, objetivo)
    fin = time.perf_counter()
    t_iterativo = fin - ini

    #bloque para medir mi recursivo
    ini = time.perf_counter()
    busqueda_secuencial_recursiva(lista_desordenada, objetivo, 0)
    fin = time.perf_counter()
    t_recursivo = fin - ini
    
    print(f"Tamaño {n:5} elementos -> Iterativo: {t_iterativo:.8f} seg | Recursivo: {t_recursivo:.8f} seg")


print("Ejecuntando purebas de busqueda binaria")
print ('/n>>> Caso: lista ordenada') 
for n in tamanos:
    lista_ordenada = list(range(n))
    objetivo = n - 1 #Busco el ultimo elemento
    
    #Bloque para medir iterativo 
    ini = time.perf_counter()
    busqueda_binaria_iterativa(lista_ordenada, objetivo)
    fin = time.perf_counter()
    t_iterativo = fin - ini

    #Bloque para medir recursivo
    ini = time.perf_counter()
    busqueda_binaria_recursiva(lista_ordenada, objetivo, 0, len(lista_ordenada) - 1)
    fin = time.perf_counter()
    t_recursivo = fin - ini

    print(f"Tamaño {n:5} elementos -> Iterativo: {t_iterativo:.8f} seg | Recursivo: {t_recursivo:.8f} seg")


    #seccion busqueda

    casos = ["ORDENADA", "DESORDENADA", "INVERTIDA"]
ordenamiento = __import__("Algoritmos de ordenamiento")

casos = ["ORDENADA", "DESORDENADA", "INVERTIDA"]
for caso in casos:
    print(f"\n>>>>>>> PROBANDO ESCENARIO: LISTA {caso} <<<<<<<")
    
    for n in tamanos:
        # Ignoramos tamaño 10000 para Burbuja y Selección porque congelarían la compu por horas
        if n == 10000:
            print(f"Tamaño {n:5} -> [Burbuja/Selección omitidos por lentitud extrema] | Ejecutando QuickSort...")
            
        # Generación de la lista base según el caso
        if caso == "ORDENADA":
            lista_base = list(range(n))
        # Generación de la lista base según el caso
        if caso == "ORDENADA":
            lista_base = list(range(n))
        elif caso == "DESORDENADA":
            lista_base = list(range(n))
            random.shuffle(lista_base)
        else: # INVERTIDA
            lista_base = list(range(n, 0, -1))
            
        # --- BURBUJA ---
        t_burb_it, t_burb_rec = "N/A", "N/A"
        if n < 10000:
            # Iterativo
            l_copy = lista_base.copy()
            ini = time.perf_counter()
            ordenamiento.burbuja_iterativa(l_copy)
            t_burb_it = f"{time.perf_counter() - ini:.8f}"
            
            # Recursivo (solo para tamaños pequeños porque colapsa rápido)
            if n <= 1000:
                try:
                    l_copy = lista_base.copy()
                    ini = time.perf_counter()
                    ordenamiento.burbuja_recursiva(l_copy)
                    t_burb_rec = f"{time.perf_counter() - ini:.8f}"
                except RecursionError:
                    t_burb_rec = "ERROR_REC"
            else:
                t_burb_rec = "ERROR_REC"

        # --- SELECCIÓN ---
        t_sel_it, t_sel_rec = "N/A", "N/A"
        if n < 10000:
            # Iterativo
            l_copy = lista_base.copy()
            ini = time.perf_counter()
            ordenamiento.seleccion_iterativa(l_copy)
            t_sel_it = f"{time.perf_counter() - ini:.8f}"
            
            # Recursivo
            if n <= 1000:
                try:
                    l_copy = lista_base.copy()
                    ini = time.perf_counter()
                    ordenamiento.seleccion_recursiva(l_copy)
                    t_sel_rec = f"{time.perf_counter() - ini:.8f}"
                except RecursionError:
                    t_sel_rec = "ERROR_REC"
            else:
                t_sel_rec = "ERROR_REC"

        # --- QUICK SORT ---
        # Iterativo
        l_copy = lista_base.copy()
        ini = time.perf_counter()
        ordenamiento.quicksort_iterativo(l_copy)
        t_quick_it = f"{time.perf_counter() - ini:.8f}"
        
        # Recursivo
        try:
            l_copy = lista_base.copy()
            ini = time.perf_counter()
            ordenamiento.quicksort_recursivo(l_copy)
            t_quick_rec = f"{time.perf_counter() - ini:.8f}"
        except RecursionError:
            t_quick_rec = "ERROR_REC"

        # Imprimir resultados del tamaño actual
        print(f"Tamaño {n:5} -> Burbuja It: {t_burb_it} | Burbuja Rec: {t_burb_rec}")
        print(f"             Selección It: {t_sel_it} | Selección Rec: {t_sel_rec}")
        print(f"             QuickSort It: {t_quick_it} | QuickSort Rec: {t_quick_rec}")
        print("-" * 60)
      

    