Algoritmo flujograma
	escribir" para saber el rendimiento del conbustible por kilometro"
	escribir "ingrese en orden: kilometraje inicial, kilometraje final, combustible usado en litros"
	leer kli, klf, combustible
	kilometros = -kli + klf
	final = kilometros * combustible
	si kilometros > -1 entonces
		escribir  combustible,"lt de gasolina le rinidieron: ",final, " kilometros"
	SiNo
		escribir"puso mal el kilometraje o llevelo al mecanico, cuamdo ha visto usted que un kilometraje va para atras "
		
	FinSi
	
FinAlgoritmo
