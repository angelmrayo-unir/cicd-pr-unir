# Actividad 1: comprensión de *Fork* y *Pull Request*

## Objetivo de aprendizaje
Comprender qué son un **fork** y un **pull request (PR)** en flujos de trabajo colaborativos basados en Git (como GitHub o GitLab), cómo se relacionan entre sí y cuándo utilizarlos para contribuir a un proyecto.

---

## 1. Concepto de *Fork*
Un **fork** es una copia personal de un repositorio existente dentro de tu propia cuenta en la plataforma de alojamiento (por ejemplo, GitHub).

* **Propósito principal:** experimentar, modificar o proponer cambios en un proyecto sin alterar el repositorio original (*upstream*) ni requerir permisos de escritura directa sobre él.
* **Independencia:** al hacer un fork, obtienes tu propio espacio de trabajo en la nube donde puedes crear ramas, hacer *commits* y probar ideas libremente.
* **Sincronización:** con el tiempo, el repositorio original puede avanzar; es buena práctica mantener tu fork actualizado respecto al repositorio base para evitar conflictos mayores.

---

## 2. Concepto de *Pull Request* (PR)
Un **pull request** es una solicitud formal para que los mantenedores de un repositorio revisen e integren (*merge*) los cambios que realizaste en una rama (ya sea de tu fork o del mismo repositorio) hacia una rama destino (habitualmente `main` o `develop`).

* **Propósito principal:** comunicar qué cambios hiciste, por qué son necesarios y someterlos a revisión de código (*code review*) y pruebas automáticas antes de incorporarlos.
* **Conversación y mejora:** permite discutir detalles, recibir comentarios, solicitar ajustes y empujar nuevos *commits* a la misma rama hasta que los cambios sean aprobados.
* **Cierre del ciclo:** una vez aceptado, el PR se fusiona en el repositorio destino; si no procede o se reemplaza, puede cerrarse.

---

## 3. Relación entre *Fork* y *Pull Request*
Ambos conceptos suelen trabajar juntos en el modelo **Fork & Pull Request** (muy común en código abierto y equipos amplios):

1. **Fork:** creas tu copia del repositorio original.
2. **Clonar y ramificar:** descargas tu fork a tu equipo y creas una rama nueva para tu tarea (por ejemplo, `fix/error-login`).
3. **Cambios y *commit*:** editas archivos y registras tus cambios con mensajes claros.
4. **Push:** subes tu rama a tu fork en la plataforma.
5. **Pull Request:** abres un PR desde tu rama en el fork hacia la rama correspondiente del repositorio original para solicitar su integración.

| Elemento | ¿Qué es? | ¿Cuándo se usa? |
| :--- | :--- | :--- |
| **Fork** | Copia de un repositorio en tu cuenta | Cuando quieres trabajar sobre un proyecto ajeno sin tocar el original directamente |
| **Pull Request** | Propuesta de fusión de cambios tras revisión | Cuando tus cambios están listos para revisarse e integrarse en una rama objetivo |

---

## 4. Preguntas de reflexión / Entregable
Responde brevemente con tus propias palabras:

1. **¿Por qué hacer un *fork* en lugar de editar directamente el repositorio original?**
2. **¿Qué diferencia hay entre hacer un *commit* y abrir un *Pull Request*?**
3. **¿Qué información debería incluir un buen *Pull Request* para facilitar su revisión?**
