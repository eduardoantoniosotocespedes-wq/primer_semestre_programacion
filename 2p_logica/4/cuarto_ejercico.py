print("BONO PARA EL TRABAJADOR CON ANTIGUEDAD")
ant = int(input("ingrese sus años de antiguedad"))
salar = float(input("ingrese su salario"))
if ant > 10 or salar < 2500:
    print(f"Su bono es: {salar * 0.20}")
elif ant > 5 and salar < 5000:
    print(f"su bono es:{salar * 0.10} ")
else:
    print(f"su bono es: {salar * 0.5}")    