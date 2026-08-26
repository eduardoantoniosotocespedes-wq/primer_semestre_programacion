Algoritmo area_heron
	escribir" para conocer el area de un triangulo mediante el metodo heron"
	escribir "ingrese los 3 lados de su triangulo:"
	leer a, b, c
	semi_p = (a+b+c)/2 
	area = rc(semi_p*(semi_p-a)*(semi_p-b)*(semi_p-c))
	escribir" el area de su triangulo por el metodo heron es: ", area
FinAlgoritmo
