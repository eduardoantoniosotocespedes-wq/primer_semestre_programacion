word1 = str(input("Ingrese una palabra"))
word2 = str(input("Ingrese una palabra diferete"))
min1 = word1.lower()
min2 = word2.lower()
if min1.strip() == min2.strip():
    print("Sus oalabras son iguales")
else:
    print("Sus palabras no son iguales ") 