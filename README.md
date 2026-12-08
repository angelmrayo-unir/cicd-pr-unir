# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

python3 main.py <filename> <dup>
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista

## Ejecución en Windows (PowerShell)

Los comandos del `Makefile` usan la sintaxis de Linux y macOS (por ejemplo, `pwd` entre comillas invertidas), por lo que no funcionan directamente en PowerShell. Estas son las alternativas equivalentes:

**Con Python 3.6 o superior instalado:**

```powershell
python main.py words.txt yes
```

**Con Docker (equivalente a `make run`):**

```powershell
docker run --rm --volume "${PWD}:/opt/app" -w /opt/app python:3.6-slim python3 main.py words.txt yes
```

El fichero `words.txt` incluido en el repositorio contiene una lista de ejemplo con palabras repetidas, útil para comprobar la diferencia entre `yes` y `no` en el segundo argumento.
