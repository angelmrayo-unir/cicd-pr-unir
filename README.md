# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

python3 main.py <filename> <dup> [order]
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista
  order: **asc|desc** (opcional), orden ascendente (por defecto) o descendente

Ejemplos con el fichero de ejemplo `words.txt` incluido en el repositorio:

    python3 main.py words.txt yes        # sin duplicados, orden ascendente
    python3 main.py words.txt yes desc   # sin duplicados, orden descendente

Las líneas vacías del fichero se ignoran.
