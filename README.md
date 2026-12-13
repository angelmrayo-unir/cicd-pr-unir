# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

python3 main.py <filename> <dup>
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista

## Ejemplo de uso

El repositorio incluye el fichero `words.txt` con una lista de frutas que contiene duplicados, para probar la aplicación:

    python3 main.py words.txt no    # ordena la lista conservando duplicados
    python3 main.py words.txt yes   # ordena la lista eliminando duplicados

También puede ejecutarse en contenedor con `make run`.
