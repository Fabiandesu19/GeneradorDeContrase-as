
Algoritmo GeneradorDeContrasenas
	
    Definir iongitud, i Como Entero
    Definir contrasena Como Cadena
	
    Escribir "GENERADOR DE CONTRASENAS"
    Escribir "Ingrese la longitud (6 a 12):"
    Leer iongitud
	
    Si iongitud >= 6 Y iongitud <= 12 Entonces
		
        contrasena <- ""
        i <- 1
		
        Mientras i <= iongitud Hacer
			
            contrasena <- contrasena + "A"
            i <- i + 1
			
        FinMientras
		
        Escribir "Su contrasena es: ", contrasena
		
    SiNo
		
        Escribir "Error: longitud no valida"
		
    FinSi
	
FinAlgoritmo

