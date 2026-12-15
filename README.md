# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

python3 main.py <filename> <dup>
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista

## Ejemplo de ejecución

El objetivo `run` del Makefile ejecuta el programa en un contenedor `python:3.14-slim` con el fichero de ejemplo `words.txt`, que incluye palabras duplicadas:

    make run

Salida esperada:

    Se leerán las palabras del fichero words.txt
    ['ansible', 'docker', 'git', 'jenkins', 'kubernetes', 'terraform']
