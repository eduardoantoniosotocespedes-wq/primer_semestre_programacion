nota = float(input("PARA SABER SI TIENE UNA NOTA APROBATORIA INGRESE SU NOTA:"))
if nota >= 90:
    print("nota de aprobacion")
elif nota >= 61 and nota <= 89:
    print("aprobado")
else:
    print("lamentable")