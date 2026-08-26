Algoritmo area_figura
	escribir "calcular el area de la figura,  ingrse los datos en orden: largo grande, base, largo pequeño."
	leer largo_g, base, largo_p
	area_t = (b*(largo_g - largo_p) / 2)
	area_r = base * largo_p
	area = area_r + area_t
	escribir "el area obtenida  de la figura es: ", area
FinAlgoritmo
