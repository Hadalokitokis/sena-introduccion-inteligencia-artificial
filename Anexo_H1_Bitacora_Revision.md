# H.1. Bitácora de revisión del código generado con GitHub Copilot

## 1. Descripción del proceso de trabajo

Durante el desarrollo de la API de tareas utilicé GitHub Copilot como herramienta de apoyo para implementar las funcionalidades solicitadas en la guía del SENA.

El proceso consistió en analizar las propuestas de código generadas por Copilot, revisar su funcionamiento, resolver dudas y ejecutar pruebas automatizadas para comprobar que las funcionalidades cumplieran con los requisitos establecidos.

La revisión del código fue importante para verificar que la API manejara correctamente tanto las operaciones exitosas como las situaciones en las que se presentan datos incorrectos o recursos inexistentes.

## 2. Registro de revisión de funcionalidades

### Funcionalidad 1. Consultar una tarea por ID

**Implementación:** Se incorporó una ruta para consultar una tarea utilizando su identificador.

**Revisión realizada:** Se comprobó el comportamiento esperado cuando la tarea existe y cuando no se encuentra.

**Decisión:** Mantener la respuesta HTTP 404 cuando el identificador no corresponde a una tarea existente.

**Justificación:** El código HTTP 404 permite informar correctamente que el recurso solicitado no fue encontrado, evitando devolver una respuesta que pueda confundirse con una consulta exitosa.

### Funcionalidad 2. Marcar una tarea como completada

**Implementación:** Se incorporó la posibilidad de actualizar una tarea mediante una solicitud PUT.

**Revisión realizada:** Se revisó que la API permitiera modificar los datos de una tarea existente y conservar el comportamiento esperado de actualización.

**Decisión:** Mantener la actualización mediante el método PUT y comprobar su comportamiento con pruebas automatizadas.

**Justificación:** La actualización permite modificar la información de las tareas sin necesidad de crear un recurso nuevo.

### Funcionalidad 3. Eliminar una tarea

**Implementación:** Se incorporó una ruta para eliminar tareas mediante su identificador.

**Revisión realizada:** Se comprobó el comportamiento de la eliminación y el manejo de identificadores que no corresponden a tareas existentes.

**Decisión:** Mantener el manejo de errores cuando se intenta eliminar una tarea inexistente.

**Justificación:** La API debe informar correctamente cuando no encuentra el recurso solicitado. Esto evita indicar que una eliminación fue exitosa cuando la tarea no existe.

### Funcionalidad 4. Filtrar tareas por estado

**Implementación:** Se incorporaron filtros para consultar tareas según su estado de completado y su condición de vencimiento.

**Revisión realizada:** Se verificó el funcionamiento de los filtros individuales y su combinación.

**Decisión:** Permitir que los filtros de estado y vencimiento puedan utilizarse conjuntamente.

**Justificación:** La combinación de filtros permite obtener resultados más específicos y facilita la consulta de tareas que cumplen varios criterios al mismo tiempo.

## 3. Decisiones técnicas tomadas durante la revisión

Durante la revisión del proyecto se identificaron y documentaron las siguientes decisiones:

| N.º | Decisión | Justificación |
|---|---|---|
| 1 | Utilizar HTTP 404 cuando una tarea no existe. | Permite informar correctamente que el recurso solicitado no fue encontrado. |
| 2 | Utilizar HTTP 422 para solicitudes con datos que no cumplen la validación. | Permite identificar errores en los datos enviados a la API. |
| 3 | Permitir la combinación de filtros de estado y vencimiento. | Facilita realizar búsquedas más específicas de las tareas. |
| 4 | Comprobar mediante pruebas el comportamiento de actualización y eliminación. | Permite verificar que las operaciones modifican los recursos correctamente y manejan los casos inexistentes. |

Estas decisiones reflejan criterios de revisión del comportamiento de la API y permiten justificar por qué se conservaron determinadas implementaciones.

## 4. Verificación mediante pruebas automatizadas

Para comprobar el funcionamiento del proyecto se utilizó pytest.

La ejecución de las pruebas permitió verificar diferentes operaciones de la API, entre ellas la creación, consulta, actualización y eliminación de tareas, así como los filtros y el manejo de errores.

**Resultado de la ejecución registrada:**

- Total de pruebas: 26.
- Pruebas aprobadas: 26.
- Pruebas fallidas: 0.

**Resultado:** Todas las pruebas ejecutadas fueron aprobadas.

## 5. Herramientas utilizadas

- GitHub Codespaces: entorno de desarrollo.
- Python: lenguaje de programación.
- FastAPI: desarrollo de la API.
- Pydantic: validación de datos.
- Pytest: ejecución de pruebas automatizadas.
- GitHub Copilot: asistencia en la generación e implementación de código.
- Git y GitHub: control de versiones y publicación del proyecto.

## 6. Conclusión

El desarrollo de la API permitió aplicar herramientas de inteligencia artificial como apoyo a la programación.

La revisión del código generado fue necesaria para comprobar que las funcionalidades cumplieran con los comportamientos esperados y manejaran correctamente los posibles errores.

Las pruebas automatizadas permitieron verificar el funcionamiento de la API y obtener un resultado de 26 pruebas aprobadas y ninguna fallida.

Esta experiencia permitió comprender que el código generado por inteligencia artificial no debe aceptarse sin revisión. Es importante analizarlo, comprobar su funcionamiento y utilizar pruebas automatizadas para verificar la calidad de la solución desarrollada.
