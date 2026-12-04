# IT Incident Analyzer

## Descripción

Aplicación web desarrollada en Python para el análisis
de incidentes tecnológicos y la generación de indicadores
operativos de gestión de servicios de TI.

Proyecto académico de la Universidad Internacional
de La Rioja (UNIR), correspondiente a la asignatura
Entornos Integración y Entrega Continua.

## Objetivo

Implementar una solución funcional mediante un flujo
colaborativo de GitHub, utilizando fork, branch,
commit, push y pull request, complementado con
pruebas automatizadas e integración continua.

## Funcionalidades

- Procesamiento de archivos CSV.
- Validación de datos.
- Dashboard interactivo.
- Cálculo de indicadores operativos.
- Cumplimiento de SLA.
- Tiempo medio de resolución (MTTR).
- Análisis de incidentes por servicio.
- Clasificación por prioridad y estado.
- Filtros dinámicos.
- Tendencia temporal de incidentes.
- Exportación de datos e indicadores CSV.
- Manejo controlado de escenarios sin datos.

## Tecnologías utilizadas

- Python 3.12
- Streamlit
- Pandas
- Plotly
- Pytest
- PyYAML
- Git
- GitHub Actions

## Estructura del proyecto

    it-incident-analyzer/
    |-- app.py
    |-- analyzer.py
    |-- requirements.txt
    |-- README.md
    |-- .gitignore
    |-- .streamlit/
    |   `-- config.toml
    |-- data/
    |   |-- generate_data.py
    |   `-- incidents.csv
    `-- tests/
        `-- test_analyzer.py

El pipeline CI se encuentra en:

    .github/workflows/ci.yml

## Instalación

Clonar el repositorio:

    git clone https://github.com/moratajc/cicd-pr-unir.git

Ingresar al repositorio:

    cd cicd-pr-unir

Seleccionar la rama de desarrollo:

    git checkout ejercicio

Ingresar al directorio de la aplicación:

    cd it-incident-analyzer

Crear el entorno virtual:

    python3.12 -m venv .venv

Activar el entorno virtual en macOS o Linux:

    source .venv/bin/activate

Instalar las dependencias:

    python -m pip install -r requirements.txt

## Ejecución

    python -m streamlit run app.py --server.address 127.0.0.1

Acceder desde el navegador:

    http://127.0.0.1:8501

## Generación de datos simulados

    python data/generate_data.py

El conjunto de datos contiene 200 incidentes
tecnológicos ficticios, generados mediante una
semilla aleatoria fija para garantizar reproducibilidad.

## Indicadores de referencia

| Indicador | Resultado |
|---|---:|
| Incidentes registrados | 200 |
| Incidentes resueltos | 190 |
| Tasa de resolución | 95.00% |
| Cumplimiento SLA | 94.74% |
| Backlog | 10 |
| Incidentes críticos | 12 |
| MTTR | 14.68 horas |

El cumplimiento SLA se calcula exclusivamente
sobre los incidentes resueltos.

## Pruebas automatizadas

    python -m pytest tests/ -v

Resultados obtenidos en el entorno local:

- Pruebas ejecutadas: 15
- Pruebas aprobadas: 15
- Pruebas fallidas: 0
- Tasa de éxito: 100%
- Tiempo de ejecución registrado: 0.71 segundos

## Integración continua

El workflow de GitHub Actions contempla:

1. Descarga del código fuente.
2. Configuración de Python 3.12.
3. Instalación de dependencias.
4. Validación de dependencias.
5. Validación sintáctica del código.
6. Ejecución de pruebas automatizadas.

## Repositorio original

https://github.com/angelmrayo-unir/cicd-pr-unir

## Repositorio fork

https://github.com/moratajc/cicd-pr-unir

## Consideraciones

La información utilizada es completamente ficticia
y tiene fines exclusivamente académicos.

Los archivos CSV exportados utilizan comas como
delimitador. Algunas configuraciones regionales
de Excel pueden requerir su importación manual.

## Autor

Jose Carlos Morataya Garcia

Universidad Internacional de La Rioja - UNIR

Versión: 1.0.0
Diciembre de 2026
