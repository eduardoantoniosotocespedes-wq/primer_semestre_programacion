comentario = []
producto = []
while True:
    print("""
Ingrese un comentario acerca de uno de los productos""")
    prod = str(input("Ingrese el nombre del producto: ")).lower().strip().split()
    coment = str(input("escriba un comentario: ")).lower().strip().split()
    if "malo" in coment:
        print("Tu comentario no cumple con las normas, intenta de nuevo.") 
    else:
        print("Comentario publicado con éxito.")    