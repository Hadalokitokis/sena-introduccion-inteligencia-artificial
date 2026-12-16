# Anexo H.1. Bitácora de revisión del código con GitHub Copilot
## Semana 1 – API de tareas

### 1. Propósito de la bitácora

Durante el desarrollo de la API de tareas utilicé GitHub Copilot como herramienta de apoyo para implementar nuevas funcionalidades y mejorar el proyecto.

Mi trabajo no consistió únicamente en incorporar código. También fue necesario revisar la lógica de cada operación, comprobar que los datos se manejaran correctamente y verificar los resultados mediante pruebas automatizadas.

En esta bitácora registro las funcionalidades desarrolladas, los aspectos que tuve en cuenta durante la revisión y las decisiones que permitieron conservar un comportamiento adecuado en la API.

---

### 2. Registro de las funcionalidades implementadas

#### Registro 1. Consultar una tarea por su identificador

**Objetivo**

Incorporar una forma de consultar individualmente una tarea utilizando su ID.

**Implementación**

En `main.py` se encuentra el endpoint `GET /tareas/{id}`, encargado de buscar una tarea dentro del diccionario donde se almacenan los registros.

Cuando el identificador existe, la API devuelve la información correspondiente. Si no encuentra la tarea, genera una respuesta HTTP 404.

**Revisión realizada**

Revisé que la consulta utilizara el identificador para localizar el registro y que no devolviera información de una tarea diferente. También tuve en cuenta el comportamiento cuando se solicita un identificador inexistente.

**Decisión y justificación**

Conservé el manejo del error HTTP 404, porque una tarea que no existe no debe presentarse como si la consulta hubiera sido exitosa. Esta respuesta permite comunicar claramente que el recurso solicitado no fue encontrado.

**Verificación**

En `test_main.py` se incluyen pruebas para comprobar la consulta de una tarea existente y el comportamiento ante identificadores inexistentes.

#### Registro 2. Actualizar una tarea y cambiar su estado

**Objetivo**

Permitir modificar la información de una tarea existente y cambiar su estado para indicar si está completada o pendiente.

**Implementación**

La API utiliza el endpoint `PUT /tareas/{id}` para actualizar una tarea. La información recibida se valida mediante el modelo `TareaNueva` y posteriormente se almacena en el diccionario de tareas.

El campo `hecha` permite identificar si una tarea está completada. Su valor predeterminado es `False`.

**Revisión realizada**

Revisé que la actualización modificara la tarea correspondiente y que la API manejara correctamente los identificadores que no existen. También consideré qué sucede cuando se omiten algunos campos durante una actualización.

**Decisión y justificación**

Mantuve la actualización mediante PUT porque permite reemplazar la información de una tarea existente. También consideré importante comprobar que el estado de la tarea no quedara con un valor inesperado cuando no se envía explícitamente.

En esta implementación, si se omite el campo `hecha`, se utiliza su valor predeterminado (`False`). Por eso es importante conocer el comportamiento del método antes de utilizarlo para modificar información.

**Verificación**

Las pruebas automatizadas comprueban la actualización de tareas, el cambio de estado y el manejo de identificadores inexistentes.

#### Registro 3. Eliminar una tarea

**Objetivo**

Agregar la posibilidad de eliminar una tarea utilizando su identificador.

**Implementación**

Se implementó el endpoint `DELETE /tareas/{id}`. La función comprueba que la tarea exista antes de eliminarla del diccionario.

Cuando la operación se realiza correctamente, la API utiliza el código de respuesta HTTP 204. Si el identificador no corresponde a una tarea existente, devuelve HTTP 404.

**Revisión realizada**

Revisé que la operación eliminara el registro correcto y que no intentara borrar una tarea inexistente. También tuve en cuenta que una eliminación exitosa no debe confundirse con una operación que no encontró el recurso.

**Decisión y justificación**

Conservé las respuestas HTTP 204 y 404 para diferenciar una eliminación exitosa de una solicitud sobre un identificador inexistente.

Esta decisión permite que quien utilice la API conozca el resultado de la operación sin generar respuestas ambiguas.

**Verificación**

En `test_main.py` se comprueban los casos de eliminación y los errores correspondientes. También se verifica el comportamiento de las tareas después de las operaciones realizadas.

#### Registro 4. Filtrar tareas por estado

**Objetivo**

Facilitar la consulta de tareas según su estado de realización.

**Implementación**

Se incorporó la posibilidad de consultar las tareas utilizando el parámetro `hecha` en el endpoint `GET /tareas`.

- `hecha=true`: permite consultar las tareas completadas.
- `hecha=false`: permite consultar las tareas pendientes.

**Revisión realizada**

Comprobé que el filtro diferenciara correctamente las tareas completadas de las pendientes. También revisé que la consulta general siguiera funcionando cuando no se proporciona ningún filtro.

**Decisión y justificación**

Mantuve el filtro como un parámetro opcional porque permite utilizar el mismo endpoint para consultar todas las tareas o solamente aquellas que cumplen una condición.

Además, la implementación permite combinar el filtro de estado con el filtro de vencimiento, lo que facilita realizar consultas más específicas.

**Verificación**

Las pruebas contemplan la consulta de tareas completadas, pendientes, resultados sin coincidencias y la combinación de filtros.

---

### 3. Reto propio: fechas límite y tareas vencidas

Como ampliación de la API, se incorporó el manejo de fechas límite para las tareas. Esta funcionalidad permite establecer una fecha para completar cada actividad y consultar cuáles se encuentran vencidas.

**¿Qué se incorporó?**

Se agregó el campo `fecha_limite`, que permite almacenar una fecha opcional para cada tarea.

También se incorporó el parámetro `vencida` en el endpoint `GET /tareas`, de manera que sea posible consultar las tareas según su condición de vencimiento.

**Criterio utilizado para determinar si una tarea está vencida**

Durante la revisión de esta funcionalidad tuve en cuenta que no todas las tareas con una fecha anterior al día actual deben considerarse vencidas.

La condición implementada establece que una tarea está vencida cuando:

1. Tiene una fecha límite registrada.
2. Su fecha límite es anterior a la fecha actual.
3. Todavía no está completada.

Por lo tanto, una tarea sin fecha límite, con fecha de hoy o que ya esté completada no se considera vencida.

**Decisión y justificación**

Consideré importante incluir el estado de la tarea en el cálculo del vencimiento. De lo contrario, una actividad completada podría aparecer como pendiente de realizar solamente porque su fecha límite ya pasó.

También se permitió combinar los filtros `hecha` y `vencida`, para obtener resultados más específicos.

**Verificación**

Las pruebas automatizadas contemplan diferentes situaciones:

- Tareas con fecha límite anterior al día actual.
- Tareas sin fecha límite.
- Tareas cuya fecha límite corresponde al día actual.
- Tareas con fechas futuras.
- Tareas completadas cuya fecha límite ya pasó.
- Combinación de los filtros de estado y vencimiento.

La implementación y su funcionamiento también están documentados en el archivo `README.md`.

---

### 4. Decisiones técnicas durante la revisión

Durante el desarrollo y la comprobación de las funcionalidades tuve en cuenta los siguientes criterios:

| N.º | Decisión | Justificación |
|---|---|---|
| 1 | Utilizar HTTP 404 cuando no existe una tarea. | Permite identificar correctamente los recursos que no fueron encontrados. |
| 2 | Mantener la validación de los datos recibidos. | Evita aceptar información que no cumple con los tipos y condiciones esperados. |
| 3 | Comprobar el comportamiento de las actualizaciones. | Permite verificar que los cambios se apliquen a la tarea correcta. |
| 4 | Utilizar HTTP 204 para las eliminaciones exitosas. | Comunica que la operación se realizó correctamente. |
| 5 | Permitir combinar los filtros de estado y vencimiento. | Facilita obtener resultados más específicos. |
| 6 | No considerar vencidas las tareas completadas. | Evita clasificar incorrectamente actividades que ya fueron realizadas. |

Estas decisiones permitieron revisar no solamente si las rutas respondían, sino también si la lógica de cada operación correspondía con el comportamiento esperado.

---

### 5. Pruebas y comprobación del proyecto

Para comprobar el funcionamiento de la API se utilizó `pytest` junto con `TestClient`.

El archivo `test_main.py` contiene pruebas para las operaciones principales y diferentes situaciones que podrían presentarse durante el uso de la aplicación.

Entre los aspectos comprobados se encuentran:

- Creación y consulta de tareas.
- Actualización de información.
- Eliminación de registros.
- Validación de datos incorrectos.
- Manejo de identificadores inexistentes.
- Consulta de tareas según su estado.
- Manejo de fechas límite.
- Identificación de tareas vencidas.
- Combinación de filtros.

**Resultado de la ejecución registrada:**

| Resultado | Cantidad |
|---|---:|
| Pruebas ejecutadas | 26 |
| Pruebas aprobadas | 26 |
| Pruebas fallidas | 0 |

El resultado registrado fue de 26 pruebas aprobadas y ninguna fallida. Esto permitió comprobar los comportamientos contemplados en el conjunto de pruebas del proyecto.

---

### 6. Herramientas utilizadas

- **GitHub Codespaces:** entorno de desarrollo utilizado para trabajar con el proyecto.
- **Python:** lenguaje de programación.
- **FastAPI:** framework utilizado para construir la API.
- **Pydantic:** validación y estructura de los datos.
- **Pytest:** ejecución de pruebas automatizadas.
- **TestClient:** comprobación de las rutas de la API.
- **GitHub Copilot:** herramienta de inteligencia artificial utilizada como apoyo durante el desarrollo.
- **Git y GitHub:** control de versiones y publicación del proyecto.

---

### 7. Conclusiones y aprendizajes

El desarrollo de esta API me permitió comprender mejor cómo se pueden utilizar las herramientas de inteligencia artificial como apoyo en la programación.

Durante el trabajo aprendí que generar una función no significa que automáticamente esté terminada. Es necesario revisar su lógica, comprobar qué sucede cuando los datos son incorrectos y verificar que las funcionalidades anteriores continúen funcionando.

También comprendí la importancia de las pruebas automatizadas, porque permiten detectar comportamientos inesperados y comprobar diferentes situaciones sin tener que revisar manualmente cada operación.

Uno de los aspectos que considero más importantes fue la incorporación de fechas límite y filtros de vencimiento. Esta ampliación permitió trabajar con condiciones adicionales y analizar casos que requieren más atención, como diferenciar una tarea vencida de una tarea que ya fue completada.

En conclusión, GitHub Copilot fue una herramienta de apoyo durante el desarrollo, pero la revisión del código y la comprobación de sus resultados siguieron siendo necesarias. Esta experiencia me permitió reconocer que utilizar inteligencia artificial para programar también requiere comprender lo que se genera, evaluar las decisiones y verificar que la solución realmente cumpla con su propósito.
