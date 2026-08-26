word =str(input("ingrese un nombre largo para delvolver las siglas: "))
espacios = word.strip()
separados = espacios.split()
siglas = []
for palabra in separados:
    if len(palabra) > 2 and palabra.lower() not in ["de", "la", "las", "del", "y"]:
        siglas.append(palabra[0])
resultado = "".join(siglas).upper()
print(f"las siglas de su titulo son {resultado}")
