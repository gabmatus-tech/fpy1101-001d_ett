juego = []

juegos = {
'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True,
'NovaStudio'],
'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False,
'BrightWorks'],
'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True,
'OrionGames'],
'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True,
'VelocityLab'],
'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False,
'GreenSeed'],
'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False,
'IronGate'],
}

inventario = {
'G001': [9990, 7],
'G002': [19990, 0],
'G003': [42990, 3],
'G004': [14990, 5],
'G005': [17990, 9],
'G006': [39990, 2],
}

def leer_opcion():
    while True:
        try:
            opcion = int(input("ingrese una opcion:"))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("debe ser una opcion valida")
        except ValueError:
            print("debe seleccionar una opcion valida")        

def validar_no_vacio(mensaje_solicitud):
    while True:
        valor = input(mensaje_solicitud)
        if len(valor) > 0:
            return valor
        print(" error: el campo no puede estar vacio")

def validar_clasificacion():
    while True:
        valor = input("ingrese clasificacion (e,t,m):")
        if valor == "e" or valor == "t" or valor == "m":
            return valor
        print("error clasificacion incorrecta:")

def validar_multiplayer():
    while True:
        valor = input(" es multiplayer (s/n)?")
        if valor == "s":
            return True
        if valor == "n":
            return False
        print("opcion invalida,vuelva a intentar:")

def validar_numero_entero_positivo(mensaje_solicitud):
    while True:
        try:
            valor = int(input("ingrese un valor"))
            if valor >= 0:
                return valor
            print("el valor debe ser mayor a 0:")
        except ValueError:
            print("debe ingresar un valor entero:")

def  validar_stock_positivo():
    while True:
        try:
            valor = int(input("ingrese el stock:"))
            if valor >= 0:
                return valor
            print("el stock debe ser mayor a 0:")
        except ValueError:
            print("debe ingresar un valor entero:")    
            
def stock_plataforma(plataforma):
    total_stock = 0
    for codigo in juegos:
        datos = juegos[codigo]
        plataforma_juego = datos[1]
        if plataforma_juego == plataforma:
            if codigo in inventario:
                total_stock = total_stock + inventario [codigo][1]
                print("el total de stock disponible es", total_stock)
                
def busqueda_precio(p_min , p_max):
    encontrados = "ninguno"
    for codigo in inventario:
        datos_inventario = inventario[codigo]
        precio = datos_inventario[0]
        stock = datos_inventario[1]

        if precio >= p_min and precio <= p_max and stock > 0:
            if codigo in juegos:
                titulo = juegos[codigo][0]
                if encontrados == "ninguno":
                    encontrados = f"' {encontrados}, '{titulo}--{codigo}'"
                else:
                    encontrados = f"{encontrados}, '{titulo}--{codigo}'"

    if encontrados == "ninguno":
        print("no hay juegos en ese rango de precio:")
    else:
        print(f"los juegos encontrados son: [{encontrados}]:")

def agregar_juego(codigo, titulo,plataforma,genero,clasificacion,multiplayer,editor,precio,stock):
    if codigo in juegos:
        return "existe"

    juegos[codigo] = [codigo, titulo,plataforma,genero,clasificacion,multiplayer,editor,precio,stock]
    inventario[codigo] = [precio , stock]
    return "agregado"

def eliminar_juego(codigo):
    if codigo in juegos:
        if codigo in inventario:
            del juego[codigo]
            del inventario[codigo]
            return "eliminado"
    else:
        return"no_existe"
    
def actualizar_precio(codigo, nuevo_precio):
    if codigo in inventario:
        inventario[codigo][0] = nuevo_precio
        return True
    else:
        return False    










def menu():
    while True:
        print("---bienvenido ala tienda gamehub---")
        print("1. stock por plataforma.")
        print("2. busqueda de juego por rango de precio.")
        print("3. actualizar precio del juego.")
        print("4. agregar juego.")
        print("5. eliminar juego.")
        print("6. salir.")
        
        opcion = leer_opcion()

        if opcion == 1:
            platafroma_consulta = input("ingrese plataforma a consultar:")
            stock_plataforma(platafroma_consulta)

        if opcion == 2:
            while True:
                try:
                    precio_minimo = int(input("ingrese precio minimo:"))
                    precio_maximo = int(input("ingrese precio maximo:"))
                    break
                except ValueError:
                    print("debe ingresar valores enteros:")
            busqueda_precio(precio_minimo, precio_maximo)


        if opcion == 3:
            while True:
                repetir_actualizacion = "s"
                while repetir_actualizacion == "s":
                    codigo = input("ingrese codigo del juego:")
                if codigo in inventario:
                    nuevo_precio = validar_numero_entero_positivo("ingrese nuevo precio:")
                    actualizar_precio(codigo, nuevo_precio)
                else:
                    print("el codigo no existe")

                repetir_actualizacion = input("desea actualizar otro precio (s/n)?")


        if opcion == 4:
            codigo = validar_no_vacio("ingrese codigo del juego:")
            titulo = validar_no_vacio("ingrese titulo:")
            plataforma = validar_no_vacio("ingrese la plataforma")
            genero = validar_no_vacio("ingrese genero")
            clasificacion = validar_clasificacion()
            multiplayer = validar_multiplayer()
            editor = validar_no_vacio("ingrese editor:")
            precio = validar_numero_entero_positivo("ingrese su precio:")
            stock = validar_stock_positivo()

            resultado_agregar = agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock)
            if resultado_agregar == "agregado":
                print("juego agregado")
            if resultado_agregar == "existe":
                print("el codigo ya existe")


        if opcion == 5:
            codigo = input("ingrese el codigo del juego")
            resultado_eliminar = eliminar_juego(codigo)
            if resultado_eliminar == "eliminado":
                print("juego eliminado")
            if resultado_eliminar == "no_existe":
                print("el codigo no existe")


        if opcion == 6:
            print("programa finalizado")
            break







menu()