# Auditoría científica del artículo sobre Mars Pathfinder

Fecha: 17 de noviembre de 2026. Revisor: Codex. Dictamen orientativo, sin sustituir la evaluación docente.

## 1. Dictamen

**Trabajo de curso defendible, con correcciones antes de la entrega.** La reconstrucción histórica es prudente y el experimento es reproducible. Hay un error verificable en el conteo de configuraciones distintas, una justificación incompleta del horizonte experimental y oportunidades de mejorar la revisión de literatura y la presentación de la contribución. No encontré evidencia de que las cifras principales publicadas se hayan inventado ni discrepancias entre los datos regenerados y los entregados. Esto no equivale a certificar ausencia de errores en todo el software.

Para una revista científica, recomendaría revisión mayor: la novedad frente al conocimiento existente y a modelos anteriores necesita una defensa más fuerte. Reproducir correctamente un mecanismo conocido constituye una contribución educativa y de reproducibilidad; por sí solo no establece una aportación científica original suficiente para cualquier revista.

## 2. Alcance y comprobaciones realizadas

- Lectura del artículo completo en `main.tex`, los cinco fragmentos `.tex` de `docs/rtos/`, sus dos CSV, `references.bib`, scripts de compilación y el LaTeX de las diapositivas.
- Inspección visual de las doce páginas de `main.pdf`, con ampliación de la página de figuras y la última página de referencias.
- Lectura dirigida del planificador, software de vuelo, semáforos, extractor de resultados, validador y pruebas de mutación para contrastar afirmaciones del artículo. No es una auditoría exhaustiva de todas las posibles ejecuciones del kernel.
- Extracción del ZIP de reproducción con `unzip` en un directorio temporal y ejecución de `make clean evidence`. Pasaron las pruebas base, de bus, contexto, determinismo y validación de trazas; se regeneraron 60 trabajos base, 28 corridas del barrido y 122 corridas de sensibilidad.
- Los cinco CSV regenerados coinciden byte por byte con los del proyecto. También coinciden los siete archivos de tablas y figuras en `docs/rtos/`.
- Compilación LaTeX/BibTeX del paquete: correcta. El texto extraído del PDF recompilado coincide con el PDF publicado. No aparecieron referencias indefinidas ni cajas desbordadas; sí siete avisos de espaciado `Underfull`.
- Se verificaron 22 claves citadas y 22 entradas bibliográficas, sin claves faltantes. Se contrastaron selectivamente referencias con las editoriales, incluida la autoría Joseph–Pandya. No se realizó una nueva auditoría exhaustiva de todos los cuartiles ni de cada afirmación de los 22 trabajos.
- Texcount: 8.292 palabras de texto. Compilación temporal sin carátula, flotantes ni bibliografía: nueve páginas, incluidos resumen y apéndices. La equivalencia de palabras/página no fue la única evidencia utilizada.

Las pruebas se hicieron en copias temporales. El artículo, sus datos y su código original no se modificaron. La extracción inicial mediante Python no conservó permisos ejecutables; repetir con `unzip` resolvió esa incidencia. No se atribuye ese problema al paquete.

## 3. Hallazgos que requieren corrección o decisión

### H1. Recuento de sensibilidad presentado como configuraciones distintas — prioridad alta

**Ubicación:** `main.tex:405`, apartado IV-F; `entornoRTOS/resultados/sensibilidad.csv`; generador `tests/experimentos.py`.

El artículo afirma que 26 de las 61 configuraciones sin herencia tuvieron incumplimientos. Son 61 filas o ejecuciones por modo, pero varias repiten la misma configuración al cruzar por separado fase, sección crítica y períodos.

Al identificar una configuración mediante `(phase_us, med3_us, select_us, med1_period_us, med2_period_us)`, se obtienen **52 configuraciones distintas por modo**, de las cuales **20 sin herencia** presentan incumplimientos. Las 52 equivalentes con herencia cumplen. Las 122 ejecuciones sí existieron: el error está en equiparar filas con puntos distintos de la cuadrícula. Hay nueve observaciones repetidas por modo, seis de ellas con fallo en S1.

**Corrección propuesta:** «Se realizaron 61 ejecuciones por modo, correspondientes a 52 configuraciones distintas. En el modo sin herencia, 20 configuraciones distintas presentaron incumplimientos; sus 52 contrapartes con herencia cumplieron en el horizonte observado». También se puede conservar 26/61 si se identifica expresamente como recuento de ejecuciones con repeticiones. No convertir ninguno de estos cocientes en una probabilidad de fallo.

### H2. Horizonte de dos segundos insuficientemente justificado — prioridad media

**Ubicación:** `main.tex:177`, `:223`, `:235`, `:405`, `:438`.

El horizonte genera quince trabajos y tres colisiones nominales. El artículo reconoce que el último chequeo queda fuera del horizonte, lo cual es correcto. Sin embargo, no justifica por qué ese horizonte resulta suficiente para las variantes que cambian períodos y fases, ni demuestra repetición del estado completo. Por ejemplo, incorporar un período de 15 ms cambia las relaciones temporales respecto al calendario nominal. Observar una combinación sin incumplimientos durante dos segundos no prueba que vaya a cumplir indefinidamente.

**Acción:** justificar el horizonte por el objetivo de estudiar ventanas locales y conservar esa limitación en toda conclusión, o añadir una prueba de extensión temporal y/o repetición de estado. No hace falta agregar intervalos de confianza a corridas deterministas idénticas.

### H3. Umbral con precisión de microsegundos: alcance correcto, robustez pendiente — prioridad media

**Ubicación:** `main.tex:239–251`, `:371`, `:440`; `entornoRTOS/src/rtos.c`, función `cpu_work()`.

El umbral 79,899–79,900 ms se reproduce y no es un error aritmético. El simulador atiende despertares en pasos de hasta 50 µs; un despertar interior a un paso puede atenderse después de su instante ideal. La discusión reconoce el límite. La exactitud observada para las fases nominales no debe presentarse como resolución general ni como estimación física del vehículo.

**Acción:** añadir una comprobación de sensibilidad al paso o un planificador que avance al siguiente evento durante las ráfagas, si se quiere defender exactitud temporal más amplia. Para el alcance actual, mantener «umbral de esta implementación con estos parámetros». No es necesario invalidar las tablas existentes.

### H4. Revisión narrativa transparente pero comparativamente superficial — prioridad media

**Ubicación:** `main.tex:165–171`, `:181`.

Es positivo que el método admita que no conserva la consulta literal de Scopus y que no promete exhaustividad. Sin embargo, la selección procede de un corpus de conveniencia con incorporaciones posteriores. Varias fuentes estudian multicore, elasticidad o memoria y su relación con el incidente es indirecta. El texto describe sus temas con mayor detalle que sus diferencias metodológicas frente a este trabajo.

**Acción:** incorporar una tabla breve de comparación: fuente, mecanismo, evidencia, limitación y uso concreto. Justificar inclusiones y exclusiones; registrar fecha y procedimiento de la selección actual. No renombrar la revisión como sistemática sin realizar un proceso reproducible de búsqueda y selección. El corpus activo de diez textos 2022–2025 resuelve el problema de antigüedad del corpus original, pero su manifiesto no demuestra por sí solo que todos cumplan una exigencia adicional Q1/Q2.

### H5. Preguntas históricas y contribución experimental poco conectadas — prioridad media

**Ubicación:** `main.tex:126–134`, `:157`, `:432`.

Las tres RQ preguntan por un incidente cuya explicación ya estaba documentada por Reeves. El aporte propio más claro aparece en la instrumentación por trabajo, la distinción entre censura y adquisición, los controles y la sensibilidad a parámetros. Falta una comparación explícita con otros modelos del caso, en particular el de Brau, para delimitar qué agrega esta implementación.

**Acción:** explicar en un párrafo qué se confirma y qué evidencia nueva produce el estudio. Una subpregunta experimental sobre condiciones de incumplimiento y límites de la herencia ayudaría; no es obligatorio cambiar las tres RQ si se articula claramente esa relación.

### H6. Evidencia actual y registros históricos conviven con métricas diferentes — prioridad media

**Ubicación:** `main.tex:231`, apéndice A; `entornoRTOS/resultados/README.md`, `test_matrix.csv`, registro maestro.

El artículo usa correctamente la espera solicitud–adquisición: S0 14 ms, S2 2 ms y S3 0 ms. Algunas pruebas y documentos históricos siguen mostrando 17/5/3 ms, porque incluyen servicio dentro de la llamada. No contradicen automáticamente los resultados: miden otra magnitud. El artículo lo explica, pero un lector del paquete puede confundirlos. La matriz histórica también conserva tamaños de barrido anteriores.

**Acción:** señalar la versión y semántica al inicio de cada documento histórico y ofrecer un único punto de entrada a la evidencia vigente. Añadir identificador de versión o hash y entorno de reproducción al apéndice. El artículo menciona un paquete pero no da una ubicación persistente para lectores externos; esto limita su reutilización fuera de la entrega del curso.

### H7. Figura principal no permite leer bien la transición — prioridad baja

**Ubicación:** Fig. 2, página PDF 8 (página impresa 7), `main.tex:344`.

Distingue correctamente observaciones, puntos fijos y censura. Pero la escala completa 0–150 ms superpone los puntos cercanos a 79,9 ms y oculta visualmente el principal resultado analítico. El texto permite reconstruirlo, la figura por sí sola no.

**Acción:** añadir una ampliación o tabla de 79,899, 79,900 y 79,901 ms con espera, adquisición, finalización/cancelación. Una línea de referencia en 119,9 ms mostraría el presupuesto de espera para completar los 5 ms propios, diferenciándolo de los 124,9 ms de censura.

### H8. Apéndices redundantes y bibliografía fragmentada — prioridad baja

**Ubicación:** `main.tex:485–528`; páginas PDF 11–12.

Los apéndices B y C reiteran cautelas ya desarrolladas en resultados y discusión. Su utilidad docente es clara, pero alargan el artículo. La tabla VII queda en la página final y divide las referencias: la entrada [1] aparece en la página anterior; [2]–[22] continúan después de la tabla.

**Acción:** conservar protocolo y tabla de trazabilidad; condensar el resto o moverlo a documentación suplementaria. Revisar la colocación del último flotante antes de la bibliografía y los siete avisos de espaciado. No encontré recortes ni superposiciones que impidan leer el PDF.

## 4. Evaluación por sección

| Parte | Aciertos | Observaciones de jurado |
|---|---|---|
| Carátula y autoría | Identifica institución, curso, docente e integrantes; presentación legible. | Es propia de una entrega universitaria y se debe excluir del límite de texto. No constituye prueba de contribución individual. |
| Título | Delimita correctamente el módulo de aterrizaje y el mecanismo. | Es largo y el comienzo «Sistemas de tiempo real (RTOS)» resulta genérico. Conviene dar visibilidad al modelo determinista si es la aportación principal. |
| Resumen | Presenta problema, método, unidad de observación, resultados y conclusión; sin citas ni cifras históricas confundidas con simuladas. | La información de censura es precisa pero densa. Mencionar desde el principio que los parámetros temporales son sintéticos mejoraría la autonomía del resumen. |
| Palabras clave | Seis términos pertinentes y específicos. | «Simulación determinista» sería una alternativa útil a un término redundante. |
| Introducción | Explica la relevancia temporal, diferencia lander/rover y formula objetivo y RQ. | La brecha de investigación se justifica principalmente por interés docente; falta delimitar la novedad frente a reconstrucciones anteriores. |
| Marco teórico | Distingue ejecución, espera y respuesta; describe bloqueo y expropiación; evita equiparar «no acotada» con infinito observado. | Mejorar síntesis comparativa del estado del arte. El uso convencional de watchdog está declarado, lo que evita atribuir automáticamente un temporizador físico al relato. |
| Método documental | Jerarquía primaria/secundaria explícita y reconocimiento de que Reeves 1997/1999 no son testimonios independientes. | Falta reconstrucción replicable de la selección bibliográfica y una justificación homogénea de fuentes tangenciales. |
| Modelo | Mapea historia y abstracción; declara costos, prioridades, reset simplificado y ausencia de calibración de vuelo. | Consolidar todos los parámetros en una tabla única y justificar horizonte y discretización. Los nombres de tareas reales no convierten el programa en emulación de VxWorks. |
| Diseño experimental | S0/S1 contrastan carga; S1/S2 herencia; S1/S3 contención; se añade sensibilidad. | La elección de fases provoca deliberadamente la colisión: es válida para estudiar el mecanismo, pero debe conservarse su carácter dirigido. Corregir el conteo de puntos únicos. |
| Métricas | Identificadores por trabajo y censura explícita evitan adjudicar al trabajo cancelado la finalización del sucesor. | La tabla de espera máxima mezcla un máximo observado y una cota inferior, aunque la nota lo explica. Dos columnas separadas facilitarían lectura. |
| Análisis matemático | Recurrencia con origen temporal, convención de empate y límites explícitos; coincide con las esperas observadas del barrido nominal. | Es un cálculo específico de ventana, no una fórmula universal. La prolongación posterior al reset no representa una traza real. Ambos límites ya están bien reconocidos. |
| Resultados históricos | Reconstrucción con rutas de llamadas, mutex, prioridades y diagnóstico atribuida a Reeves. | Una cronología breve del diagnóstico y parche ayudaría; no es imprescindible para la demostración temporal. |
| Resultados experimentales | Tablas regenerables; diferencia espera/servicio; registra adquisición sin finalización en casos de frontera. | H1 es el error numérico-editorial principal. El horizonte corto limita afirmaciones de cumplimiento general. |
| Discusión | Responde cada RQ y reconoce límites históricos, de implementación y de generalización. | Falta comparación más profunda con modelos alternativos. Algunas cautelas se repiten en los apéndices. |
| Conclusiones | Se derivan de los resultados y no presentan los 2 ms como medida del vuelo. | Conviene cerrar con contribución y límites en menos espacio; preservar «en las configuraciones ensayadas». |
| Referencias | 22 entradas resueltas; artículos clásicos y fuentes primarias; distinción de antecedentes y corpus reciente. | Uniformar registros web y tesis, comprobar fecha editorial de las páginas web y mantener fechas de consulta. No atribuir cuartiles a documentos individuales sin indicar revista, año y categoría. |
| Apéndices | Permiten localizar datos y reproducirlos. | Condensar repeticiones, añadir versión/entorno y ubicación del paquete. |
| LaTeX y PDF | Compilación correcta, tablas y figuras consistentes, sin citas indefinidas ni desbordamientos. | Espaciado irregular puntual, última tabla intercalada con bibliografía y metadatos PDF de título/autor vacíos. Son mejoras editoriales. |

## 5. Aciertos científicos que deben conservarse

1. **Separación entre vuelo y experimento.** El texto reconoce que 125 ms es la cadencia histórica del bus y que la ventana local del distribuidor es una abstracción. Los niveles numéricos y costos son convenciones locales.
2. **Tratamiento de la censura.** No calcula una falsa duración completa del bloqueo al producirse el reset. Tampoco interpreta la respuesta de los trabajos sobrevivientes de S1 como mejora del sistema.
3. **Controles causales útiles.** S3 retira la dependencia y mantiene la carga. Su papel experimental y sus límites como corrección de una biblioteca real están expresados.
4. **Verificación independiente del resumen interno.** Extraer marcas por trabajo reduce el riesgo de reproducir una métrica agregada mal definida, aunque las marcas siguen viniendo del mismo programa.
5. **Herencia con límites.** Las pruebas de empate muestran que habilitar PIP no garantiza cualquier plazo. No se generaliza el único mutex a cadenas transitivas o multicore.
6. **No se inventa estadística.** Cada configuración es determinista; el texto no ofrece probabilidades ni intervalos de confianza injustificados.
7. **Reproducción real.** La compilación y regeneración desde el ZIP funcionaron y produjeron los datos publicados. Esta es una fortaleza comprobada en esta auditoría.

## 6. Bibliografía y verificación externa selectiva

La página editorial de Oxford confirma dos autores, M. Joseph y P. Pandya, y páginas 390–395 de volumen 29(5), 1986: https://academic.oup.com/comjnl/article-abstract/29/5/390/486162. La duda histórica del registro maestro no debe tratarse como un defecto vigente del artículo.

La editorial de Lee et al. confirma *Empirical Software Engineering* 27, artículo 142 (2022), DOI 10.1007/s10664-022-10170-1: https://link.springer.com/article/10.1007/s10664-022-10170-1. Su foco en margen al plazo y restricciones respalda el uso limitado que hace el manuscrito.

El registro editorial de ChamelIoT identifica el volumen 60 y páginas 150–196 (2024), coherentes con la referencia: https://doi.org/10.1007/s11241-023-09412-2. El año 2023 dentro del DOI no determina por sí solo el año de edición del fascículo.

La existencia de 22 citas correctamente resueltas prueba integridad de enlaces internos, no exactitud de cada afirmación. Esta auditoría no certifica indexación ni cuartiles del nuevo corpus.

## 7. Diapositivas: observaciones complementarias del LaTeX

Se leyó también `slides/presentacion.tex`. Las cifras centrales coinciden con el artículo. Sin embargo, la lámina «Cómo se solucionó» combina el arreglo histórico con una caja de resultados S2 sin repetir allí que son simulados. «El peor caso de carga importa, y tiene umbral» necesita limitarse a la parametrización estudiada, pues la sensibilidad muestra dependencia de fase y períodos. Falta una lámina de fuentes o citas breves para el relato histórico. La auditoría visual detallada corresponde a `main.pdf`, no al PDF de las diapositivas.

## 8. Preguntas previsibles del jurado

1. ¿Qué resultado es propio si la causa y el arreglo ya fueron explicados por Reeves?
2. ¿Por qué la fase es 499 ms y qué cambia con otras fases?
3. ¿De dónde salen los costos de CPU? ¿Qué datos del vuelo permiten calibrarlos?
4. ¿Cómo se defiende un umbral de 1 µs en un simulador con pasos de hasta 50 µs?
5. ¿Por qué dos segundos permiten sostener la conclusión que se afirma?
6. ¿Por qué hay 61 filas pero solo 52 configuraciones distintas por modo?
7. ¿Qué diferencia hay entre 124,9 ms de espera censurada, 125 ms de plazo y los 5 ms propios del distribuidor?
8. ¿Qué garantizan las pruebas de mutación y qué errores podrían quedar sin detectar?
9. ¿Por qué S3 es un control útil pero no una propuesta directa de parche para VxWorks?
10. ¿Puede un tercero regenerar el artículo usando únicamente el paquete entregado?

## 9. Orden de corrección recomendado

1. Corregir H1 en resultados, resumen de sensibilidad y registros operativos que lo repitan.
2. Precisar la contribución y la suficiencia del horizonte para esa contribución.
3. Reforzar la sensibilidad temporal si se pretende defender exactitud más allá del caso nominal.
4. Mejorar la tabla comparativa bibliográfica y la identificación de la versión reproducible.
5. Condensar apéndices, ampliar la transición en la figura y ordenar la bibliografía.
6. Revisar en equipo las respuestas a las preguntas del jurado.

No corresponde rechazar el trabajo por tener doce páginas totales: la comprobación de solo texto produjo nueve. Tampoco corresponde exigir que las fuentes históricas de Reeves estén publicadas en los últimos cinco años: sustentan el caso y están separadas del corpus reciente.
