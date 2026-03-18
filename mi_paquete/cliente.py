class Cliente:
    def __init__(self, nombre, apellido, correo, direccion):
        # Atributos 🔥
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.direccion = direccion
        self.carrito = []

    def __str__(self):
        # Este es el nombre que se ve luego 🔥
        return f"Cliente: {self.nombre} {self.apellido}"

    # Simular que el cliente agrega algo al carrito🔥
    def agregar_al_carrito(self, producto):
        self.carrito.append(producto)
        print(f"{producto} ha sido agregado al carrito de {self.nombre}.")

    # Mostrar información de contacto🔥
    def mostrar_contacto(self):
        print(f"Enviar promociones a: {self.correo} (Dirección: {self.direccion})")