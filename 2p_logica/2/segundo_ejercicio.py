print("CONTROL DE ACCESO")
edad = int(input("porfavor ingrese su edad: "))
if edad <0:
    print("Edad no valida")
elif edad >= 18:
    print("Acceso concedido al sistema")
else:
    print("Acceso denegado: Eres menor de edad.")    