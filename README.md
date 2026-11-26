# API de gestión de tareas - SENA

## Propósito del proyecto

Esta API permite gestionar tareas para practicar los conceptos básicos del desarrollo backend con Python y FastAPI.

### Características

- Crear tareas.
- Listar todas las tareas o filtrarlas por estado.
- Consultar una tarea por su identificador.
- Actualizar el título, el estado y la fecha límite de una tarea.
- `PUT` reemplaza los datos de la tarea; si se omite `hecha`, su valor vuelve a `False`.
- Eliminar tareas.
- Documentación interactiva con Swagger UI.

## Fechas límite y tareas vencidas

Al crear o actualizar una tarea, puedes incluir el campo opcional `fecha_limite` con una fecha en formato ISO `YYYY-MM-DD`. Si no se especifica, la tarea no tiene fecha límite.

Una tarea está vencida únicamente si su fecha límite es anterior a hoy y la tarea no está completada. Por tanto, las tareas sin fecha límite, con fecha límite de hoy o completadas no están vencidas.

El endpoint `GET /tareas` admite los filtros opcionales `vencida=true` para listar tareas vencidas y `vencida=false` para listar las que no están vencidas, incluidas las tareas sin fecha límite. Por ejemplo:

```http
GET /tareas?vencida=true
```

Los filtros `hecha` y `vencida` se pueden combinar; cuando se proporcionan ambos, se aplican las dos condiciones. Por ejemplo, `GET /tareas?hecha=false&vencida=true` lista tareas pendientes que están vencidas.

## Tecnologías utilizadas

- Python 3.10 o superior
- FastAPI
- Pydantic 2
- Uvicorn
- Pytest y TestClient

## Crear y activar el entorno virtual

En la raíz del proyecto, crea un entorno virtual:

```bash
python -m venv .venv
```

Actívalo según tu sistema operativo:

- Linux o macOS:

```bash
source .venv/bin/activate
```

- Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

## Instalar las dependencias

Con el entorno virtual activado, instala las dependencias del archivo `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

## Ejecutar la API

Inicia el servidor de desarrollo con Uvicorn:

```bash
uvicorn main:app --reload
```

La API estará disponible en `http://127.0.0.1:8000`.

## Acceder a la documentación Swagger

Abre la documentación interactiva en:

- Swagger UI: `http://127.0.0.1:8000/docs`

Desde `/docs` puedes consultar los endpoints y probarlos directamente desde el navegador.

## Ejecutar las pruebas

Desde la raíz del proyecto y con el entorno virtual activado, ejecuta el conjunto completo de pruebas:

```bash
python -m pytest -v
```

## Almacenamiento de las tareas

Las tareas se almacenan en memoria dentro de un diccionario de Python. Los datos no se guardan en una base de datos ni en archivos, por lo que se pierden al detener o reiniciar la aplicación.
