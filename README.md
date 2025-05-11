# Repo para EIEC - DevOps - UNIR cambiado

Este repositorio nos servirá para demostrar el uso de Git en la asignatura de EIEC y muchas cosas mas.

Los comandos del Makefile funcionarán en Linux y MacOS. En caso de usar Windows, necesitarás adaptarlos o ejecutarlos en una máquina virtual Linux.

## Configuración del entorno

A modo de recordatorio, a continuación se muestra la configuración base,necesaria para clonar en local, un repositorio de github usando ssh.

### Configurar variables globales en Git

Abre una terminal y ejecuta los siguientes comandos para establecer tu nombre y correo de manera global (aplican a todos tus repositorios Git):

```bash
git config --global user.name "Tu Nombre"
# Idealmente el correo de la cuenta de github
git config --global user.email "tu.correo@example.com" 

# Verifica con
git config --list
basado en 
```

### Crear clave SSH ed25519 y registrar el agente

Genera una clave segura con ed25519 y registra el agente para futuras conexiones.

```sh
# Generar clave SSH
ssh-keygen -t ed25519 -C "tu.correo@example.com"

# Acepta la ubicación por defecto (presiona Enter)
# Opcional: añade una passphrase para mayor seguridad

# Iniciar el agente SSH
eval "$(ssh-agent -s)"

# Añadir tu clave privada al agente
ssh-add ~/.ssh/id_ed25519
```

Ahora copia tu clave pública:

```sh
cat ~/.ssh/id_ed25519.pub
```

Luego, ve a GitHub → Settings → SSH and GPG keys y pega ahí tu clave pública.


### Usar SSH para clonar repositorios

Una vez añadida tu clave SSH a GitHub, puedes clonar repositorios así:

```sh
git clone git@github.com:tu-usuario/nombre-del-repo.git
```
Para probar que la conexión es exitosa:

```sh
ssh -T git@github.com
```
Deberías ver un mensaje como:

```sh
Hi tu-usuario! You've successfully authenticated...
```


## Ejecución
Ahora que dispones dispones del la version local, puede seguir los siguientes para ejecutarla:

python3 main.py <filename> <dup>
  filename: **ruta** al fichero que contiene la lista de palabras, una por línea
  dup: **yes|no**, yes para eliminar palabras duplicadas, no para mantener la lista.


## Colaboración

Este documento fue actualizado por **Xicotencatl Lopez**, para facilitar la configuración de Git y SSH en sistemas basados en distribuciones Debian de Linux.
  
### Contacto
* Correo Institucional: [saulxicotencatl.lopez932@comunidadunir.net](mailto:saulxicotencatl.lopez932@comunidadunir.net)
* GitHub: [@sxlopez](https://github.com/sxlopez)
