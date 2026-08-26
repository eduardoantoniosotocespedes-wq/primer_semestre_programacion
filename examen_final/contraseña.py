while True:
    print("ingrese una contraseña: ")
    contraseña = str(input("respomnda aqui")).strip().upper()
    if contraseña == "12345":
        print("contraseña insegura")
    else:
        print("contraseña segura")