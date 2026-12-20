"""
Archivo: main.py
Programa 2: Programación Orientada a Objetos
Crea objetos de la clase Mascota y ejecuta sus métodos.

Nombre: Marco Ambo
"""

# Se importa la clase desde el archivo mascota.py
from mascota import Mascota


mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# ----- Uso de los métodos de cada objeto -----
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
