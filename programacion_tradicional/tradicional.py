"""
Programa 1: Programación Tradicional
Sistema básico de gestión de mascotas usando solo variables y funciones.
No se utilizan clases ni objetos.

Nombre: Marco Ambo

"""


def pedir_edad():
    """Solicita la edad por teclado y valida que sea un número entero no negativo."""
    while True:
        texto = input("Edad (en años): ")
        if texto.isdigit():
            return int(texto)
        print("  La edad debe ser un número entero. Intente de nuevo.")


def registrar_mascota():
    """Solicita los datos de la mascota y los devuelve como variables separadas."""
    print("\n--- Registro de mascota ---")
    nombre = input("Nombre: ").strip()
    especie = input("Especie (perro, gato, etc.): ").strip()
    edad = pedir_edad()
    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra la información de la mascota de forma organizada."""
    print("\n=== Información de la mascota ===")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} año(s)")
    print("=================================")


# ----- Programa principal -----

nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)
