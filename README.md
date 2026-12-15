# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

python3 main.py <filename> <dup>
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista

## Fichero de ejemplo

El repositorio incluye `words.txt`, una lista de palabras de ejemplo (una por línea y con algunas repetidas) que utiliza el objetivo `run` del Makefile:

    python3 main.py words.txt yes

## Pruebas unitarias

El fichero `test_main.py` contiene pruebas unitarias de `sort_list` y `remove_duplicates_from_list`, y pruebas que ejecutan `main.py` con el fichero de ejemplo. Solo requieren la biblioteca estándar de Python:

    python3 -m unittest -v

También pueden ejecutarse en un contenedor con la misma imagen que usa el objetivo `run`:

    make test
