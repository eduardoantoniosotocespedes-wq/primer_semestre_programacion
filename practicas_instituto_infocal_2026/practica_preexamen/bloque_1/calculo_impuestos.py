producto = str(input("ingrese su producto: "))
precio = float(input("ingrese el precio"))
iva = 1.13
precio_final = precio *iva
print(f"Su producto {producto} de {precio}bs con un inpuesto de {iva} ahora cuesta {precio_final} el IVA es un impuesto alvalor agregado ")