Algoritmo area_semicirculo
	escribir "hallar el area de la figura, ingrese radio, hipotenusa."
	leer radio, hipotenusa 
	cateto = rc((hipotenusa * hipotenusa)*(radio * radio))
	area_t = 2 *(radio * cateto) / 2
	area_c = (3.1416 * radio * radio) / 2
	area = area_c + area_t
	escribir "el area de la figura es: ", area
FinAlgoritmo
