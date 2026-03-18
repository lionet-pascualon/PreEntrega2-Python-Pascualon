import sys
import os
# Esto le dice a Python que mire en la carpeta actual
sys.path.append(os.getcwd())

from mi_paquete.cliente import Cliente
# Cliente de prueba
cliente1 = Cliente("Ivan", "Casco", "ivan@correo.com", "Calle Falsa 123")


# Prueba de métodos
print(cliente1) # Esto usa el método __str__
cliente1.agregar_al_carrito("Teclado Mecánico")
cliente1.mostrar_contacto()