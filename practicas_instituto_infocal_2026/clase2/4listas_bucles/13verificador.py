word = str(input("Ingrese una palabra para saber si es un palindromo"))
solido = word.strip()
alreves =(word[::-1])
if word == alreves:
    print(f"la palaba {word} si es un palindromo")
else:
    print("la palabra no es un palindromo")    