# Clase Producto
class Producto:
    def __init__(self, nombre, precio):
        # Atributos del producto
        self.nombre = nombre
        self.precio = precio

    def mostrar_info(self):
        # Método para mostrar la información del producto
        print("Producto:", self.nombre)
        print("Precio: $", self.precio)


# Clase Tienda
class Tienda:
    def __init__(self, nombre):
        # Atributo de la tienda
        self.nombre = nombre
        self.productos = []  # Lista para guardar productos

    def agregar_producto(self, producto):
        # Método para agregar un producto a la tienda
        self.productos.append(producto)
        print("Producto agregado correctamente.")

    def mostrar_productos(self):
        # Método para mostrar todos los productos de la tienda
        print("Productos disponibles en", self.nombre)
        for producto in self.productos:
            producto.mostrar_info()
            print("------------------")


# Crear objetos
tienda1 = Tienda("Tienda Don Mario")

producto1 = Producto("Arroz", 2.50)
producto2 = Producto("Azúcar", 1.80)

# Usar los métodos
tienda1.agregar_producto(producto1)
tienda1.agregar_producto(producto2)

tienda1.mostrar_productos()
