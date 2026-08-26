Algoritmo Tiempo_viaje
    Escribir "Ingresa la distancia entre ciudades en kl y la velocidad constante en km/h:  "
    Leer distancia, velocidad
    Si velocidad <= 0 Entonces
        Escribir "Error: La velocidad debe ser mayor a 0"
    Sino
        tiempoTotal = distancia / velocidad  
        horas = trunc(tiempoTotal) 
        minutos = redon((tiempoTotal - horas) * 60)
        Escribir "El autobús tardará ", horas, " horas y ", minutos, " minutos en llegar."
    FinSi
FinAlgoritmo
