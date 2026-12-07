# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

python3 main.py <filename> <dup>
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista

## Fichero de ejemplo

Se incluye el fichero `words.txt` con una lista de palabras (con algunos duplicados) para poder probar el programa directamente:

    python3 main.py words.txt yes   # elimina duplicados y ordena
    python3 main.py words.txt no    # mantiene duplicados y ordena

También puede ejecutarse con Docker mediante `make run`, que utiliza este mismo fichero.
