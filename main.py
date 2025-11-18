from models.refugio import Refugio

# Crear refugio y registrar mascotas
refugio = Refugio()
refugio.registrar_mascota("Luna")
refugio.registrar_mascota("Max")
refugio.registrar_mascota("Rocky")

# Crear adoptante
adoptante = input("Ingrese el nombre del adoptante: ")

# Menú interactivo
while True:
    print("\n--- MENÚ ---")
    print("1. Listar mascotas disponibles")
    print("2. Adoptar una mascota")
    print("3. Ver mascotas adoptadas")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        disponibles = refugio.listar_disponibles()
        if disponibles:
            print("Mascotas disponibles:")
            for m in disponibles:
                print(f"- {m.nombre}")
        else:
            print("No hay mascotas disponibles.")
    
    elif opcion == "2":
        nombre = input("Ingrese el nombre de la mascota a adoptar: ")
        refugio.asignar_adopcion(nombre, adoptante)
    
    elif opcion == "3":
        print("Mascotas adoptadas:")
        for m in refugio._Refugio__mascotas:
            if m.adoptada:
                print(f"- {m.nombre} (Adoptante: {m.adoptante})")
    
    elif opcion == "4":
        print("Gracias por usar el sistema. ¡Hasta pronto!")
        break
    
    else:
        print("Opción inválida. Intente de nuevo.")
        
