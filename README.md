# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

Los comandos del Makefile funcionan en **Linux, macOS y Windows**.

## Requisitos

### Windows

- **Python 3.6 o superior** (`python --version`). En Windows el ejecutable es `python`, no `python3`.
- **GNU Make**: `scoop install make` o `choco install make`. Comprueba con `make --version`.
- **Docker Desktop** con el backend **WSL 2** activo (sólo si vas a usar `make run`).
  `make run-local` no necesita Docker.

### macOS / Linux

- Python 3 y `make` (en macOS: `xcode-select --install`; en Debian/Ubuntu: `sudo apt install make`).
- Docker, si vas a usar `make run`.

## Ejecución

```bash
make run          # ejecuta main.py dentro de un contenedor python:3.6-slim
make run-local    # ejecuta main.py con el Python del sistema (sin Docker)
make run FILE=otra_lista.txt DUP=no
```

`make run-local` usa `python` en Windows y `python3` en macOS/Linux; se puede
forzar otro intérprete con `make run-local PYTHON=python3.12`.

`make` sin argumentos equivale a `make run`.

También se puede invocar el script directamente:

```bash
# Windows
python main.py <filename> <dup>

# macOS / Linux
python3 main.py <filename> <dup>
```

  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  (por defecto `words.txt`)
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista
  (por defecto `yes`)

Si el fichero no existe, el programa muestra un aviso y ordena una lista de ejemplo
con las casas de Hogwarts. El fichero se lee en UTF-8 (con o sin BOM) y, si está
guardado en ANSI (cp1252), se reintenta con esa codificación.
