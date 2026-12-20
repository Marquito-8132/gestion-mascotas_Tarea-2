"""
Archivo: mascota.py
Contiene la definición de la clase Mascota.
"""


class Mascota:
    """
    Clase que representa una mascota.

    Abstracción
    """

    # Sonidos conocidos según la especie 
    SONIDOS = {
        "perro": "¡Guau guau!",
        "gato": "¡Miau!",
        "pajaro": "¡Pío pío!",
        "pájaro": "¡Pío pío!",
        "vaca": "¡Muuu!",
    }

    def __init__(self, nombre, especie, edad):
        """Constructor: inicializa los atributos de cada objeto Mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota de forma organizada."""
        print("=== Información de la mascota ===")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} año(s)")

    def hacer_sonido(self):
        """Muestra el sonido que hace la mascota según su especie."""
        sonido = self.SONIDOS.get(self.especie.lower(), "(sonido desconocido)")
        print(f"{self.nombre} dice: {sonido}")
