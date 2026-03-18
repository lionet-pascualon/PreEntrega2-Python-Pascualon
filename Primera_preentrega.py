base_de_datos = {}

def registrar_usuario():
    usuario = input("Ingrese su nombre de usuario: ")
    
    if usuario in base_de_datos:
        print("Error: el usuario ya existe")
    else:
        contraseña = input("Ingrese su contraseña: ")
        base_de_datos[usuario] = contraseña
        print("Usuario registrado con éxito")

def mostrar_usuarios():
    print("\n--- Usuarios Registrados ---")
    if not base_de_datos:
        print("La base de datos está vacía.")
    else:
        for usuario, contraseña in base_de_datos.items():
            print(f"Usuario: {usuario} | Contraseña: {contraseña}")

def login_usuario():
    print("\n--- Login ---")
    usuario = input("Usuario: ")
    contraseña = input("Contraseña: ")
    
    if usuario in base_de_datos and base_de_datos[usuario] == contraseña:
        print(f"¡Bienvenido {usuario}!  sesión iniciada correctamente.")
    else:
        print("Error: Usuario o contraseña incorrecto.")

def menu():
    while True:
        print("\n--- SISTEMA DE LOGIN ---")
        print("1. Registrar Usuario")
        print("2. Mostrar Usuarios")
        print("3. Iniciar Sesión")
        print("4. Salir")

        opcion = input("Elija una opción: ")

        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            mostrar_usuarios()
        elif opcion == "3":
            login_usuario()
        elif opcion == "4":
            print("Saliendo del programa...¡Nos vemos pronto!")
            break 
        else:
            print("Opción no válida, intente de nuevo.")

# Esto iniciaria el programa correctamente
if __name__ == "__main__":
    menu()