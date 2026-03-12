from collections import deque

# Diccionario con colas por prioridad
colas = {
    "alta": deque(),
    "normal": deque(),
    "baja": deque()
}

# Orden de prioridad
orden_prioridad = ["alta", "normal", "baja"]

# Función para agregar un evento
def agregar_evento():
    evento = input("Ingrese el nombre del evento: ")
    prioridad = input("Ingrese la prioridad (alta, normal, baja): ").lower()
    if prioridad in colas:
        colas[prioridad].append(evento)
        print(f">>> Evento agregado a la cola '{prioridad}': {evento}")
    else:
        print(">>> Ingrese una opción válida.")

# Función para procesar un evento
def procesar_siguiente_evento():
    for prioridad in orden_prioridad:
        if colas[prioridad]:
            evento = colas[prioridad].popleft()
            print(f">>> Procesando [{prioridad.upper()}]: {evento}")
            return
    print(">>> No hay eventos para procesar.")

# Función para procesar todos los eventos
def procesar_todos():
    print("Procesando todos los eventos... ")
    while any(colas[prioridad] for prioridad in orden_prioridad):
        procesar_siguiente_evento()

# Función para ver el estado actual
def ver_estado():
    print("\n Estado actual de las colas:")
    for prioridad in orden_prioridad:
        print(f"{prioridad.capitalize()}: {list(colas[prioridad])}")
    print("------------------------------------\n")

# Función para eliminar un evento específico
def eliminar_evento():
    nombre = input("Ingrese el nombre del evento a eliminar: ")
    encontrado = False
    for prioridad in orden_prioridad:
        if nombre in colas[prioridad]:
            colas[prioridad].remove(nombre)
            print(f">>> Evento eliminado de la cola '{prioridad}': {nombre}")
            encontrado = True
            break
    if not encontrado:
        print(">>> Evento no encontrado.")

# Menú principal
def menu():
    while True:
        print("\n--- GESTIÓN DE EVENTOS CON PRIORIDAD ---")
        print("1. Insertar nuevo evento")
        print("2. Procesar siguiente evento")
        print("3. Procesar todos los eventos")
        print("4. Ver estado de las colas")
        print("5. Eliminar un evento")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_evento()
        elif opcion == "2":
            procesar_siguiente_evento()
        elif opcion == "3":
            procesar_todos()
        elif opcion == "4":
            ver_estado()
        elif opcion == "5":
            eliminar_evento()
        elif opcion == "6":
            print("Saliendo del programa.")
            break
        else:
            print(">>> Opción no válida. Intente de nuevo.")

# Ejecutar el menú
menu()
