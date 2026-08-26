user = "eduardo"
print("/////SISTEMA DE AUNTENTICACION:  ")
while True:
    name = str(input("Porfavor ingrese el nombre Eduardo porfavor: ")).lower().strip()
    if name == user:
        print("Bienbenido al sistema")
        break
    elif name == "fin":
        print("Saliendo...")
        break
    else:
        print("Error intente denuevo")       