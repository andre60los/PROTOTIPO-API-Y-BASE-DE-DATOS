import heapq

class NodoHuffman:
    def __init__(self, caracter, frecuencia):
        self.caracter = caracter
        self.frecuencia = frecuencia
        self.izquierda = None
        self.derecha = None

    # Para que heapq compare nodos por frecuencia
    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia

def generar_codigos(nodo, codigo_actual, codigos_huffman):
    if nodo is None:
        return

    # Nodo hoja
    if nodo.izquierda is None and nodo.derecha is None:
        codigos_huffman[nodo.caracter] = codigo_actual

    generar_codigos(nodo.izquierda, codigo_actual + "0", codigos_huffman)
    generar_codigos(nodo.derecha, codigo_actual + "1", codigos_huffman)

def construir_arbol_huffman(caracteres, frecuencias):
    heap = []

    # Crear nodos hoja y agregarlos al heap
    for i in range(len(caracteres)):
        heapq.heappush(heap, NodoHuffman(caracteres[i], frecuencias[i]))

    # Construcción del árbol
    while len(heap) > 1:
        nodo1 = heapq.heappop(heap)
        nodo2 = heapq.heappop(heap)

        nodo_interno = NodoHuffman(None, nodo1.frecuencia + nodo2.frecuencia)
        nodo_interno.izquierda = nodo1
        nodo_interno.derecha = nodo2

        heapq.heappush(heap, nodo_interno)

    return heap[0]

# Programa principal
if __name__ == "__main__":
    n = int(input("Ingrese la cantidad de caracteres: "))

    caracteres = []
    frecuencias = []

    print("Ingrese los caracteres:")
    for _ in range(n):
        caracteres.append(input().strip())

    print("Ingrese las frecuencias:")
    for _ in range(n):
        frecuencias.append(int(input()))

    raiz = construir_arbol_huffman(caracteres, frecuencias)
    codigos = {}
    generar_codigos(raiz, "", codigos)

    print("\nCódigos Huffman:")
    for caracter in codigos:
        print(f"{caracter}: {codigos[caracter]}")
