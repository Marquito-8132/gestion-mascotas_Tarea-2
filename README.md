# Sistema de gestión de mascotas: programación tradicional vs. POO

Este proyecto resuelve el mismo problema con dos enfoques: **registrar y mostrar la información básica de una mascota** (nombre, especie y edad).

## Estructura del proyecto

```
gestion_mascotas/
├── README.md
├── programacion_tradicional/
│   └── tradicional.py
└── programacion_poo/
    ├── main.py
    └── mascota.py
```

## Programa 1: Programación tradicional

Archivo: `programacion_tradicional/tradicional.py`

- Usa solo **variables y funciones**; no usa clases ni objetos.
- `registrar_mascota()` pide el nombre, la especie y la edad por teclado.
- `pedir_edad()` valida que la edad sea un número entero.
- `mostrar_mascota()` imprime la información de forma organizada.

**Ejecución:**

```
cd programacion_tradicional
python tradicional.py
```

## Programa 2: Programación Orientada a Objetos

Archivos: `programacion_poo/mascota.py` y `programacion_poo/main.py`

- **Clase:** `Mascota`, definida en `mascota.py`.
- **Atributos:** `nombre`, `especie` y `edad`.
- **Métodos:** `mostrar_informacion()` y `hacer_sonido()`.
- **Objetos:** `main.py` crea dos mascotas (`Max`, perro, y `Luna`, gato) y ejecuta sus métodos.
- **Abstracción:** la clase reúne solo los datos y acciones esenciales de una mascota. Quien la usa llama a `hacer_sonido()` sin necesidad de saber cómo se elige el sonido según la especie.

**Ejecución:**

```
cd programacion_poo
python main.py
```

## Comparación entre ambos enfoques

| Aspecto | Programación tradicional | POO |
| --- | --- | --- |
| Organización | Datos en variables sueltas y funciones separadas | Datos y comportamiento unidos en la clase `Mascota` |
| Varias mascotas | Requiere más variables por cada mascota | Basta con crear un objeto nuevo |
| Reutilización | Las funciones dependen de recibir cada dato por parámetro | La clase se importa y se reutiliza en cualquier archivo |
| Mantenimiento | Un dato nuevo obliga a cambiar varias funciones | Un dato nuevo se agrega en un solo lugar: la clase |

## Requisitos

- Python 3
- Visual Studio Code u otro IDE compatible con Python
