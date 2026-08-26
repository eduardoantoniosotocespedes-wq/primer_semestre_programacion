while True:
    frace = str(input("Ingrese una frase porfavor: ")).lower().strip().split()
    if "triste" in frace:
        frace("triste", "feliz")
        print(frace)
    else:
        frace.upper()
        print(frace)   