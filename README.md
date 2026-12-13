
# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas más.

---

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Ejecución

```bash
python3 main.py <filename> <dup> [order]
```

### Parámetros

- `filename`: ruta al fichero que contiene la lista de palabras, una por línea.
- `dup`: yes para eliminar palabras duplicadas o no para mantenerlas.
- `order`: parámetro opcional que permite seleccionar el orden de las palabras:
  - `asc`: orden ascendente (A-Z).
  - `desc`: orden descendente (Z-A).

Si no se especifica el orden, se utiliza el orden ascendente por defecto.

### Ejemplos de ejecución

Orden ascendente:

```bash
python3 main.py words.txt no asc
```

Orden descendente:

```bash
python3 main.py words.txt no desc
```

Orden descendente eliminando duplicados:

```bash
python3 main.py words.txt yes desc
```

### Nueva funcionalidad

Se incorpora la posibilidad de seleccionar el orden de clasificación de las palabras mediante un tercer argumento opcional, manteniendo la compatibilidad con el funcionamiento original de la aplicación.
