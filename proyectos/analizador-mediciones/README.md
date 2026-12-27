# Analizador de mediciones experimentales

## Descripción

Programa desarrollado en Python para analizar mediciones experimentales almacenadas en un archivo de texto.

## Funcionalidades

- Lectura de datos desde un archivo TXT.
- Conversión de cadenas a números decimales.
- Omisión de líneas vacías.
- Cálculo de la media aritmética.
- Identificación del valor mínimo y máximo.
- Generación automática de un informe estadístico.

## Tecnologías

- Python 3
- pathlib
- Archivos de texto

## Estructura del proyecto

```text
analizador-mediciones/
├── analizador.py
├── mediciones.txt
├── informe.txt
└── README.md
```

## Ejecución

Desde la carpeta del proyecto:

```bash
python analizador.py
```

Desde la raíz del repositorio:

```bash
python proyectos/analizador-mediciones/analizador.py
```

## Ejemplo de resultados

Con los datos de ejemplo, el programa obtiene:

- Cantidad de mediciones: 6
- Media: 13.0
- Mínimo: 11.8
- Máximo: 14.1

El informe se guarda automáticamente en `informe.txt`.

