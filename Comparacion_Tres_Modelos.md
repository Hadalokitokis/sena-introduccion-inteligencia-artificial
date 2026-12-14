   # Comparación de tres modelos de inteligencia artificial

## Prompt utilizado

Escribe en Python una función que valide un número de cédula colombiana y sus pruebas con pytest. La función debe recibir una cédula como cadena de texto o número entero y devolver True si cumple con el formato establecido o False si no lo cumple. Incluye pruebas con pytest para verificar casos válidos e inválidos, considerando datos vacíos, espacios, letras, números negativos, decimales y tipos de datos incorrectos. Entrega el código de la función y el código de las pruebas en archivos separados. Explica brevemente cómo ejecutar las pruebas.

## Resultados de ejecución

| Criterio | Gemini | DeepSeek | Kimi |
|---|---:|---:|---:|
| Pruebas ejecutadas | 24 | 45 | 30 |
| Pruebas aprobadas | 24 | 45 | 30 |
| Pruebas fallidas | 0 | 0 | 0 |
| Tiempo de ejecución | 0.09 s | 0.08 s | 0.06 s |
| Resultado | Aprobado | Aprobado | Aprobado |

## Análisis de los resultados

Los tres modelos generaron soluciones que superaron las pruebas ejecutadas con pytest. Gemini obtuvo 24 pruebas aprobadas, DeepSeek 45 y Kimi 30.

Kimi registró el menor tiempo de ejecución, con 0.06 segundos. Sin embargo, este dato no significa necesariamente que su solución sea mejor, porque los conjuntos de pruebas tenían diferentes cantidades de casos.

En cuanto a la lógica, los modelos utilizaron diferentes criterios para definir la longitud válida de una cédula. Gemini estableció un rango de 3 a 10 dígitos, mientras que DeepSeek y Kimi utilizaron de 6 a 10 dígitos. Por esta razón, sus criterios no son completamente equivalentes.

También se identificó que DeepSeek y Kimi utilizan el método `isdigit()`, que puede aceptar determinados caracteres numéricos Unicode. Esto representa una oportunidad de mejora si se requiere aceptar exclusivamente dígitos ASCII.

## Conclusión

Los tres modelos demostraron que pueden generar código funcional para validar entradas y crear pruebas automatizadas con pytest. En las ejecuciones realizadas, todos obtuvieron cero pruebas fallidas.

DeepSeek presentó la mayor cantidad de pruebas aprobadas, mientras que Kimi tuvo el menor tiempo de ejecución. No obstante, no es posible determinar cuál es el mejor únicamente con estos resultados, ya que las pruebas y las reglas de validación fueron diferentes.

La comparación demuestra la importancia de revisar el código generado, comprobar sus resultados mediante pruebas y analizar sus limitaciones antes de utilizarlo en un proyecto.
