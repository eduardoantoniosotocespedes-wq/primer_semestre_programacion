Algoritmo psuedocodigo
	escribir"Para calcular el total a pagar ingrese: lectura anterior(kwh) , lectura actual(kwh) y precio por kilovatio"
	leer lec_a, lec_p, precio
	klw = - lec_a + lec_p
	precio_t = klw * precio
	escribir "El precio total a pagar es: ",precio_t, "Bs de: ",klw,"(kwh)"
FinAlgoritmo
