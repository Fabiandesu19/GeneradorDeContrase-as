Proyecto integrador: Generador seguro de contraseñas

Estudiante: Fabian Andrés Paredes Zambrano · Fecha: 13/12/2026

Introducción

Las nuevas tecnologías cambiaron la forma de estudiar, trabajar, comprar y comunicarnos. Casi todas estas actividades dependen de cuentas protegidas con una contraseña. Este proyecto analiza ese impacto y desarrolla una solución sencilla para crear contraseñas más difíciles de adivinar.

Descripción del problema

Muchas personas usan contraseñas cortas, basadas en datos personales, o repiten la misma en varios servicios. Si una se filtra, varias cuentas quedan expuestas. Hace falta una herramienta simple que proponga contraseñas variadas y muestre qué tan fuertes son.
Objetivo: desarrollar un programa de consola que genere contraseñas según la longitud y los tipos de caracteres que elija el usuario.
Alcance: genera y evalúa contraseñas. No las guarda ni las envía.

Relación con los contenidos de la asignatura

Análisis y diseño:
Casos de uso, diagrama de flujo y diagrama de paquetes

Herramientas de desarrollo:
Editor de código y GitHub para el control de versiones

Estructuras condicionales:
Validación de datos y nivel de fortaleza

Estructuras repetitivas:
Menú, validación y generación carácter por carácter

Organización del código:
Funciones comentadas; tuplas, listas y diccionarios

Explicación del sistema desarrollado

El sistema está escrito en Python, con funciones, tuplas, listas y diccionarios, sin librerías importadas. Combina operadores aritméticos, relacionales y lógicos con bucles. Funciona así:
1.  Muestra un menú para generar una contraseña, ver el resumen de la sesión o salir.
2.  Pide una longitud entre 8 y 32 y valida que sea un número.
3.  Pregunta si se usarán mayúsculas, minúsculas, números y símbolos. Exige al menos dos tipos.
4.  Pide un texto al azar para variar el resultado.
5.  Genera la contraseña y comprueba que incluya todos los tipos elegidos.
6.  Muestra la contraseña y su fortaleza: débil, media o fuerte.

