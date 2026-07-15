libros ={
    "L001":["Sombras del sur", "A. Rojas", "novela", 2019, "AndesPress",False],
    "L002":["Python en Ruta", "A. Rojas", "tecnologia", 2023, "Codebooks",True],
    "L003":["Mar y Viento", "C.Silva", "poesia", 2017, "Litoral",False],
    "L004":["Historia Breve", "J.Perez", "historia", 2015, "Cronos",False],
    "L005":["Mundos Lejanos", "L.Torres", "ciencia ficcion", 2021, "Orion",True],
    "L006":["Cocina Simple", "R. Soto", "cocina", 2018, "Sabores",False]

}

prestamos = {
 "L001":[500, 4],
 "L002":[700, 0],
 "L003":[300, 10],
 "L004":[400, 2],
 "L005":[600, 1],
 "L006":[350, 6]

}

def leer_opcion():
    print("========= MENU PRINCIPAL ============")
    print("1.- Copias de genero")
    print("2.- Busqueda de libros por rango de multa")
    print("3.- Actualizar multa de libro")
    print("4.- Agregar libro")
    print("5.- Eliminar libro")
    print("6.- Salir")
    print("=======================================")

    while True:
        try:
            opc = int(input("Ingrese una Opcion: "))
            if 1 <= opc <= 6:
                return opc
            else:
                print("Ingrese un Numero Entero ")
        except ValueError:
            print(" Error de tipo Numerico. ")     

def copias_genero(genero,libros,prestamos ):
    cont = 0
    for codigo in libros:
        if libros[codigo][2] == genero:
            copiaDisponible = prestamos[codigo][1]
            cont += copiaDisponible

    print(f"El Total de copias disponibles e {cont}")   

def validarVacio(texto):
    if texto.strip() != "":
        return True
    return False

def crearCodigo():
    while True:
        codigo = input("Ingrese el Codigo")
        if  validarVacio(codigo):
            return codigo
        else:
            print("Ingrese el codigo sin espacios ni vacio. ")
        
def crearTitulo():
    while True:
        titulo = input("Ingrese el Titulo")
        if  validarVacio(titulo):
            return titulo
        else:
            print("Ingrese el titulo sin espacios ni vacio. ")

def crearAutor():
    while True:
        autor = input("Ingrese el Titulo")
        if  validarVacio(autor):
            return autor
        else:
            print("Ingrese el Autor sin espacios ni vacio. ")           

def crearGenero():
    while True:
        genero = input("Ingrese el Titulo")
        if  validarVacio(genero):
            return genero
        else:
            print("Ingrese el Genero sin espacios ni vacio. ")

def validarAño(año):
    if año > 0:
        return True
    return False

def crearAño():
    while True:
        año = int(input("Ingrese el Año: "))
        if validarAño(año):
            return año
        else:
            print("Ingrese un Año mayor que cero. ")

def crearEditorial():
    while True:
        editorial = input("Ingrese el Titulo")
        if  validarVacio(editorial):
            return editorial
        else:
            print("Ingrese el editorial sin espacios ni vacio. ")

def validarEs_novelas(es_novela):
    if  es_novela == "s" or es_novela == "n":
        return True
    return False

def crearEs_novela():
    while True:
        es_novela = input("Ingrese la Novela: ").lower()
        if  validarEs_novelas(es_novela):
            return es_novela
        else:
            print("Ingrese una Novela  ")  

def validarPrecio_multa(precio_multa):
    if precio_multa > 0:
        return True
    return False   

def crearPrecio_multa():
    while True:
        precio_multa = input("Ingrese el precio de la Multa: ")
        if  validarPrecio_multa(precio_multa):
            return precio_multa
        else:
            print(" Ingrese un precio mayor que cero.  ") 

def validarCopias_disponibles(copias_disponibles):
    if copias_disponibles >=0:
        return True
    return False   

def crearCopias_disponibles():
    while True:
        copias_disponibles= input("Ingrese el precio de la Multa: ")
        if  crearCopias_disponibles():
            return copias_disponibles
        else:
            print(" Ingrese una copia  mayor o igual que cero.  ") 

def buscar_codigo(codigo,libros):
    if codigo in libros:
        if codigo == codigo: return True
    return False



def eliminarLibro(codigo,libros,prestamos):
    codigoEncontrado = buscar_codigo(codigo,libros)
    if codigoEncontrado:
        libros.pop(codigoEncontrado)
        prestamos.pop(codigoEncontrado)
        return True
    else:
        False
       


def agregarLibro(libros):
    codigo = crearCodigo()
    titulo = crearTitulo()
    autor = crearAutor()
    genero = crearGenero()
    año = crearAño()
    editorial = crearEditorial()
    es_novela = crearEs_novela()

    if es_novela == "s":
        es_novela = True
    else:
        es_novela = False
            
    precio_multa = crearPrecio_multa()
    copias_disponibles = crearCopias_disponibles()

    libros[codigo] = [codigo,titulo,autor,genero,año,editorial,es_novela,]
    prestamos[codigo] = [precio_multa,copias_disponibles]


while True:
    opc = leer_opcion()

    if opc == 1:
       genero = input("Ingrese genero a buscar ").lower()
       copias_genero(genero,libros,prestamos )
   
    elif opc == 2:
        codigo = input("Ingrese un codigo: ")
        buscar_codigo(codigo,libros)
       
       
   
    elif opc == 3:
       pass
   
    elif opc == 4:
       agregarLibro(libros)
       
   
    elif opc == 5:
        codigo = input("Ingrese un codigo: ")
        eliminado = eliminarLibro(codigo,libros,prestamos)
        if eliminado:
            print ("Libro eliminado ")
        else:
            print("Código no existente.")    
        
    
    elif opc == 6:
       print("Programa Finalizado.")
       break
   



                       

