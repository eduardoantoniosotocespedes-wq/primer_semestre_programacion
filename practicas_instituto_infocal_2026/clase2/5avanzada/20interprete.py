while True:
    texto = input("Ingresa un comando: ")
    texto_minuscula = texto.lower()
    
    if texto_minuscula == "exit":
        print("Saliendo...")
        break
    else:
        texto_minuscula.startswith("log:")
        contenido = texto[4:]  