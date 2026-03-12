productos = []

print("Escriba el nombre del producto y su precio. Escriba 'fin' para terminar.")

while True:
    producto = input("Producto: ")
    if producto.lower().strip() == "fin":
        break

    precio_str = input("Precio: ")
    try:
        precio = float(precio_str)
        productos.append((producto.strip(), precio)) 
    except ValueError:
        print("Precio inválido. Intenta de nuevo.")

productos.sort()

print("\nLista de productos:")
for prod, prec in productos:
    print(f"{prod}: ${prec:.2f}")
