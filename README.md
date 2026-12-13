# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

python3 main.py <filename> <dup>
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista


## Funcionalidad de cálculo de factorial

Se incorpora una función que permite calcular el factorial de números enteros no negativos, incluyendo la validación de entradas y el tratamiento de valores incorrectos.

## Pruebas unitarias

Para verificar el funcionamiento de la implementación, ejecutar:

python -m unittest test_factorial -v