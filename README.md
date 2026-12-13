# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

python3 main.py <filename> <dup>
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista

El programa muestra la lista de palabras ordenada y, por cada palabra que queda en la lista:
 - cuántas veces aparece en el fichero original
  - cuántas letras tiene

Ejemplo de salida con `yes`:

``` bash
['ave', 'gato', 'perro']
ave: aparece 1 vez, tiene 3 letras
gato: aparece 3 veces, tiene 4 letras
perro: aparece 2 veces, tiene 5 letras
```
