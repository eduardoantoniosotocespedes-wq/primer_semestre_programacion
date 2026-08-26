password = str(input("ingrese una contraseña contenga: clave ni 123"))
unodostres = "123" in password
clave = "clave" in password
if unodostres == False and clave == False:
    print("Su contraseña es valida")
else:
    print("su contraseña es invalida")    