# Repo para EIEC - DevOps - UNIR

Este repositorio contiene un ejemplo sencillo para practicar flujos de Git y automatización con `Makefile` en la asignatura de EIEC.

---

Contenido principal

- `main.py`: script principal que procesa una lista de palabras.
- `Makefile`: tareas de ayuda (desarrolladas para Linux/macOS).

## Requisitos

- Python 3.8+ instalado.
- En Windows, se recomienda usar WSL o una VM para ejecutar las recetas de `Makefile` sin cambios.

## Instalación (opcional)

No hay dependencias externas obligatorias. Para crear un entorno virtual (recomendado):

```bash
python3 -m venv .venv
source .venv/bin/activate  # macOS / Linux
.venv\Scripts\activate     # Windows (PowerShell)
```

## Uso

Ejecuta el script indicando el fichero con una palabra por línea y si quieres eliminar duplicados:

```bash
python3 main.py <ruta_al_fichero> <yes|no>
```

- `<ruta_al_fichero>`: ruta al fichero con palabras (una por línea).
- `<yes|no>`: `yes` para eliminar duplicados, `no` para mantener todos los elementos.

Ejemplo:

```bash
python3 main.py data/palabras.txt yes
```

## Notas sobre `Makefile` y Windows

Las recetas del `Makefile` están pensadas para entornos Unix (Linux/macOS). En Windows puedes:

- Ejecutar las tareas dentro de WSL o una VM Linux.
- Reproducir manualmente los comandos del `Makefile` en PowerShell adaptando la sintaxis.
