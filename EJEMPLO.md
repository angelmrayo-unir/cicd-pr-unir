# Ejemplo de ejecución

Guarda estas cuatro líneas en `palabras.txt` en el mismo directorio que `main.py`.

```text
pera
manzana
pera
uva
```

## Eliminar duplicados

```console
python3 main.py palabras.txt yes
```

La última línea muestra `['manzana', 'pera', 'uva']`.

## Conservar duplicados

```console
python3 main.py palabras.txt no
```

La última línea muestra `['manzana', 'pera', 'pera', 'uva']`.

En Windows también se puede ejecutar con `py -3` en lugar de `python3` si se usa el iniciador de Python.
