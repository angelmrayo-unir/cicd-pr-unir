.PHONY: all run run-local

# Valores por defecto (se pueden sobrescribir: make run FILE=otro.txt DUP=no)
ifeq ($(OS),Windows_NT)
PYTHON ?= python
else
PYTHON ?= python3
endif
IMAGE  ?= python:3.6-slim
FILE   ?= words.txt
DUP    ?= yes

# Docker Desktop acepta tanto "C:/ruta" como "C:\ruta": $(CURDIR) usa "/" y
# funciona en Windows, macOS y Linux sin depender de `pwd`.
# Git Bash (MSYS) reescribe rutas como /opt/app al invocar docker.exe; se
# desactiva esa conversión para que el contenedor use siempre /opt/app.
export MSYS_NO_PATHCONV := 1
export MSYS2_ARG_CONV_EXCL := *

all: run

# Ejecución en contenedor (requiere Docker; en Windows, Docker Desktop + WSL 2)
run:
	docker run --rm --volume "$(CURDIR):/opt/app" --env PYTHONPATH=/opt/app -w /opt/app $(IMAGE) python3 main.py $(FILE) $(DUP)

# Ejecución con el Python instalado en el equipo (sin Docker)
run-local:
	$(PYTHON) main.py $(FILE) $(DUP)
