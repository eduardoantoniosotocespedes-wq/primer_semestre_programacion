Algoritmo pseudocodigos
	escribir " Un vendedor recibe un sueldo base más un 10% de comisión sobre el total de sus ventas mensuales. El algoritmo debe recibir el sueldo base y el monto de sus tres ventas más importantes del mes, calculando el pago total que recibirá el vendedor."
	escribir" ingrese: sueldo base, y tres de sus mejores ventas "
	leer suel_b, vent_1, vent_2, vent_3
	suma = vent_1 + vent_2 + vent_3
	porcent = suma * 0.10
	escribir "El sueldo total a recibir mas comisiones es: ",suel_b + porcent, "$" 
	
FinAlgoritmo
