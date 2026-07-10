def leerOpcion():
    while True:
        print("""
    ========== MENÚ PRINCIPAL ==========
    1. Unidades por tipo de arreglo
    2. Búsqueda de arreglos por rango de precio
    3. Actualizar precio de arreglo
    4. Agregar arreglo
    5. Eliminar arreglo
    6. Salir
    =====================================
    """)
        try:        
            opcion = int(input("Ingrese una opcion"))
            if opcion <= 0 or opcion > 6:
                print("Ingrese una opcion valida entre 1 y 6")
            else:
                return opcion    
        except ValueError:
            print("Ingrese una opcion valida entre 1 y 6")

arreglos = {
    'FLO1': ['Ramo Primavera', 'ramo', 'rosado', 'M', True,'primavera'],
    'FLO2': ['Caja Elegante', 'caja', 'blanco', 'L', True, 'todo año'],
    'FLO3': ['Ramo Solar', 'ramo', 'amarillo', 'S', False, 'verano'],
    'FLO4': ['Centro Mesa', 'centro', 'rojo', 'M', True, 'todo año'],
    'FLO5': ['Ramo Bosque', 'ramo', 'verde', 'L', False, 'otoño'],
    'FLO6': ['Caja Noche', 'caja', 'morado', 'M', True, 'invierno'],
}

bodega = {
    'FLO1': [15990, 8],
    'FLO2': [29990, 3],
    'FLO3': [9990, 12],
    'FLO4': [24990, 5],
    'FLO5': [19990, 0],
    'FLO6': [22990, 6],
}


