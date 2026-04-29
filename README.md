# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

python3 main.py <filename> <dup>
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea (opcional, por defecto `words.txt`)
  dup: **yes|no** (opcional), `yes` para eliminar palabras duplicadas, `no` para mantener la lista

Además de ordenar la lista, el script ahora genera un informe con:
- número total y único de palabras
- palabra más larga
- palíndromos detectados
- letras más frecuentes
- grupos de anagramas
