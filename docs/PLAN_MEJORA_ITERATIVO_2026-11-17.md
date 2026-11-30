# Plan de mejora por iteraciones — investigación RTOS / Mars Pathfinder

Fecha: 17 de noviembre de 2026. Estado: mejoras locales verificadas (I01–I19, I22–I34); I21 cerrada con conservación del mapa histórico sin uso inferencial. I20 pendiente de acceso institucional; I35 pendiente humana. Cierre detallado: docs/mejora/CIERRE_2026-11-17.md.

## 1. Objetivo y alcance que se conservan

Mejorar la investigación existente sobre sistemas operativos en tiempo real mediante el estudio del fallo de VxWorks en el ordenador del módulo de aterrizaje Mars Pathfinder. Se conservan el tema, la tesis causal, RQ1–RQ3, la estructura principal del artículo, las fuentes pertinentes, el modelo C11/x86-64 y los contrastes S0–S3. La mejora busca precisión, respaldo bibliográfico, trazabilidad, robustez experimental y claridad de exposición.

Las tres preguntas siguen organizando el trabajo: causa y condiciones; manifestación y supervisión; corrección y evidencia. La sensibilidad y el análisis matemático refuerzan esas preguntas. No se requiere crear otra pregunta ni cambiar de tema para explicar mejor la contribución.

## 2. Qué hace cada parte y qué debe mejorar

| Parte | Función en la investigación actual | Mejora prevista |
|---|---|---|
| Introducción | Justifica la corrección temporal y presenta el caso y las RQ. | Explicar mejor el aporte de la reconstrucción y el experimento dentro de RTOS. |
| Marco teórico | Explica prioridades, estados, mutex, inversión, PIP y supervisión. | Conectar cada concepto con el mecanismo estudiado y comparar fuentes. |
| Método documental | Jerarquiza Reeves y fuentes secundarias; describe revisión narrativa. | Alinear corpus, matriz, citas y procedencia sin inventar una búsqueda retrospectiva. |
| Método experimental | Define tareas, costos sintéticos, fases, recursos y controles. | Reunir parámetros y justificar horizonte, discretización y unidad de análisis. |
| Instrumentación | Sigue cada trabajo desde liberación hasta finalización/cancelación. | Mantener separación entre espera, sección crítica, respuesta y censura. |
| Análisis matemático | Predice una ventana nominal de interferencia y su frontera. | Precisar sus condiciones y contrastar sensibilidad numérica. |
| Resultados | Reconstruyen el incidente y muestran escenarios, barridos y sensibilidad. | Corregir recuentos, hacer visible la transición y añadir pruebas acotadas. |
| Discusión | Responde las RQ y distingue alcance local, histórico y general. | Incorporar resultados de robustez, sin prometer garantías universales. |
| Conclusiones | Sintetizan las respuestas y lecciones de diseño de RTOS. | Comprobar que cada afirmación tenga evidencia previa. |
| Apéndices y paquete | Permiten revisar y reproducir el estudio. | Reducir repetición, identificar versión y facilitar reproducción externa. |
| Slides y film | Comunican el caso y el experimento. | Alinear cifras, fuentes y etiquetas de tiempos simulados. |

## 3. Base de datos y documentos revisados para este plan

Se continúa la auditoría del mismo día, que leyó el artículo y su LaTeX, inspeccionó el PDF y reprodujo el paquete. Para este plan se procesaron todas las filas de los CSV experimentales y bibliográficos disponibles, el contenido tabular de los tres XLSX, los eventos de las cuatro trazas estructuradas y el inventario de logs y hashes. Se revisaron además configuración, argumentos del ejecutable, extractor y generador de figuras. Los 133 logs se leyeron para inventario; ello no sustituye volver a ejecutar cada prueba histórica. No se ha releído íntegramente cada publicación del corpus en este turno: las fichas previas y la auditoría sirven de base, y las verificaciones de afirmaciones concretas están programadas abajo.

| Insumo | Estado comprobado | Consecuencia para el plan |
|---|---|---|
| `resultados/trabajos.csv` | 60 trabajos: 57 completos y 3 incumplidos; los fallos son S1, trabajos 4, 8 y 12. | Fuente primaria de cifras locales. |
| `resultados/escenarios.csv` | Cuatro resúmenes: S0/S1/S2/S3 = 0/3/0/0 incumplimientos. Esperas: 14 ms / censura a 124,9 ms / 2 ms / 0 ms. | Valores de regresión de la versión actual. |
| `resultados/barrido_v2.csv` | 28 filas, 14 cargas por dos modos. La transición nominal está entre 79.899 y 79.900 µs de carga. | Ampliación visual y verificación de sensibilidad al paso. |
| `resultados/sensibilidad.csv` | 122 corridas; 61 por modo, pero 52 configuraciones distintas por modo. En S1 fallan 26 filas, correspondientes a 20 configuraciones distintas. | Corregir la unidad del recuento; conservar las observaciones originales. |
| `resultados/limite_plazo.csv` | Tres casos con finalización candidata antes, en y después del límite. | Mantener prueba específica del empate. |
| Barridos y cálculo anteriores | 11 filas por archivo; usan la métrica histórica de llamada completa. | Marcar su versión y significado; evitar mezclarlos con espera del mutex. |
| Mutaciones y matriz histórica | Diez mutaciones registradas; matriz de pruebas con entradas de versiones anteriores. | Conservar procedencia; actualizar solo evidencias realmente repetidas. |
| `out/s*_data.js` | 545/631/652/640 eventos en S0/S1/S2/S3; sus resúmenes todavía usan `max_block_ms`. | Etiquetar esa métrica y distinguirla de los CSV por trabajo. |
| Corpus activo | Diez DOI, ediciones 2022–2025; incluye Lee, Silva y Prause. | Manifiesto rector de selección reciente. |
| Matrices XLSX | Las hojas de corpus/extra­cción conservan siete de los diez DOI activos; faltan las tres incorporaciones. | Actualización de matriz por lotes pequeños. |
| Scopus original | Diez registros de búsqueda; solo cinco DOI coinciden con el corpus activo. | La cobertura actual no es el antiguo 8/10. Exportación nueva o limitación explícita. |
| RIS, BibTeX y VOSviewer históricos | Documentan el conjunto anterior. | Reconciliar derivados por DOI con el manifiesto activo. |
| Código de tiempo | Duración fija en `config.h`, parada en `scenario.c`, extractor con 2.000.000 µs y plazo de 125.000 µs fijos. | Generalizar medición antes de ampliar duración. |
| Registro de trazas | `MAX_TRACE_EVENTS=2048` en `trace.c`. | Una prueba larga debe detectar y evitar truncamiento antes de aceptar resultados. |
| Artículo | 22 referencias; 12 páginas totales, 9 de texto en la comprobación temporal anterior. | Preservar extensión válida; verificar de nuevo tras cambios. |

Rutas experimentales de esta tabla relativas a `entornoRTOS/`; bibliográficas relativas a `fuentes/analisis_bibliografico/`. Los PDFs permanecen en la raíz de `fuentes/`. Matrices y mapas permanecen en su directorio de análisis.

## 4. Regla de ejecución y verificación

Cada iteración debe producir un cambio acotado y un registro con: entrada, archivos afectados, comprobación realizada, resultado y siguiente paso. Estados: pendiente → en curso → verificada; o en corrección si falla.

1. Leer los archivos y contratos que afectan esa iteración.
2. Guardar una referencia recuperable del estado que se va a cambiar, respetando cambios previos del usuario.
3. Ejecutar únicamente el cambio definido.
4. Hacer la comprobación específica indicada; compilar o ejecutar regresiones cuando corresponda.
5. Si falla, conservar evidencia del fallo, corregir la misma iteración y repetir la comprobación. No marcarla terminada ni avanzar a una tarea que dependa de ella.
6. Si pasa, registrar evidencia, actualizar los `AGENTS.md` afectados y continuar con la siguiente sin pedir confirmación para cada paso rutinario.

Una ejecución lenta se divide en lotes y comunica progreso. No se repite toda la batería después de una corrección tipográfica. Una prueba que cambia un resultado científico no se fuerza para que reproduzca el valor esperado: se investiga, se documenta y se actualiza la interpretación si procede. Los pasos que requieren acceso externo o participación humana se dejan identificados; no se declaran completados por el paso del tiempo.

## 5. Iteraciones detalladas

Cada fila es una unidad de trabajo. Cuando una fila contiene tres documentos o fuentes, se cierra un registro por documento antes de continuar. El orden recomendado es numérico; las dependencias indicadas son obligatorias.

### A. Datos y significado de las métricas

| ID / estado | Cambio pequeño y propósito | Archivos o salida | Comprobación de cierre |
|---|---|---|---|
| I00 — verificada | Leer y reconciliar la base para formular este plan. | Este plan y auditoría previa. | Recuento de CSV, trazas, corpus y limitaciones documentado; distingue trabajo ya realizado de trabajo propuesto. |
| I01 — verificada | Fijar una referencia del estado actual antes de editar. | Manifiesto de versión con hashes de fuente, datos, figuras y paquetes. | Todos los archivos listados existen; comparación con el paquete auditado; diferencias explicadas. No rehacer todavía experimentos. |
| I02 — verificada | Añadir resumen de configuraciones únicas, conservando las 122 filas. | Extractor/resumen de sensibilidad; clave formada por fase, carga, sección y dos períodos, además del modo. | 61 corridas y 52 configuraciones por modo; 20 configuraciones fallidas en S1; repeticiones con idéntico desenlace; cero fallos en S2. |
| I03 — verificada | Corregir solo los recuentos y su vocabulario. Depende de I02. | IV-F de `main.tex`, estado vigente de contratos y referencias al recuento. | Cada número coincide con el resumen; 26/61 solo se usa como corridas, 20/52 como configuraciones; compilación correcta. |
| I04 — verificada | Documentar el significado de cada métrica y del dato vacío. | Diccionario breve; cabeceras aclaratorias en documentación vigente/histórica y visor. | Espera S2=2 ms y llamada histórica=5 ms están ambas explicadas; cero y ausencia no se confunden; censura no se trata como finalización. |
| I05 — verificada | Consolidar parámetros y procedencia. | Tabla de configuración: tarea, prioridad, costo, período, fase, recurso; columna histórico/sintético. | Concordancia con `config.h`, `scenario.c`, `flight_sw.c` y fuentes; cada unidad explícita; ninguna prioridad local atribuida al vuelo. |

### B. Robustez experimental sin cambiar el mecanismo investigado

| ID / estado | Cambio pequeño y propósito | Archivos o salida | Comprobación de cierre |
|---|---|---|---|
| I06 — verificada | Hacer configurable el horizonte y registrarlo en salida, conservando 2 s por defecto. | Configuración, parada, argumentos y cabecera de trazas. | Sin opción adicional, mismos trabajos, tiempos y eventos semánticos que la base; probar un horizonte corto y su parada. |
| I07 — verificada | Adaptar el extractor a horizonte explícito y al cierre de observación. Depende de I06. | `tests/experimentos.py`, pruebas pequeñas de eventos de límite. | Un trabajo pendiente al terminar la observación no se clasifica automáticamente como incumplido; se conservan los 60 resultados base y la regla de empate. |
| I08 — verificada | Asegurar trazas completas en corridas largas. | Aviso/contador de truncamiento o almacenamiento adecuado; salida ligera cuando proceda. | Ensayo que exceda la capacidad anterior: conserva eventos finales o falla explícitamente; nunca acepta silencio tras 2048 registros. |
| I09 — verificada | Comparar horizonte de 2, 4 y 8 s en los cuatro escenarios nominales. Depende de I07–I08. | CSV de robustez temporal separado de los cinco CSV base. | Coinciden los trabajos comunes anteriores al corte; los fallos nuevos se explican por calendario; cada denominador y trabajo fuera del horizonte identificado. No exigir el mismo número absoluto de reinicios. |
| I10 — verificada | Extender el control a sensibilidad, por lotes de hasta ocho configuraciones únicas. | Comparación de las 52 configuraciones pareadas a 2 y 8 s; ampliación adicional solo si hay diferencias. | Cada punto mantiene o cambia su desenlace con evidencia; no se infiere cumplimiento infinito. Justificar horizonte por alcance local, no solo por ausencia de fallos. |
| I11 — verificada | Parametrizar el paso de CPU manteniendo 50 µs por defecto. | `cpu_work()`, configuración y registro del paso usado. | La configuración por defecto conserva la base; caso de despertar interior a un paso muestra cómo se atiende; no cambia política de prioridad ni reset. |
| I12 — verificada | Comprobar la transición nominal con pasos de 50, 10 y 1 µs. Depende de I11. | Nueve casos S1: tres cargas 79.899/79.900/79.901 µs por tres pasos; después sus pares S2. | Comparar solicitud, adquisición, fin y chequeo; documentar igualdad o diferencia; memoria/registro completos. |
| I13 — verificada | Ensayar desfases no alineados en un lote pequeño predefinido. | Fases 498.999, 499.000 y 499.001 µs, carga 79.900 µs, S1/S2, pasos 50/10/1 µs. | Cuantificar diferencias de tiempo y cambios de desenlace. Si aparecen, explicar el límite numérico y decidir una comprobación dirigida adicional. Un motor de eventos exactos solo se considerará si la evidencia exige corregir el actual. |
| I14 — verificada | Consolidar qué robustez quedó demostrada. Depende de I09–I13. | Párrafo de método y límites; tabla breve de comprobaciones. | Todas las afirmaciones proceden de corridas guardadas. Una diferencia explicada puede cerrar la iteración; ocultarla o imponer el resultado nominal no. |

### C. Fuentes y herramientas bibliográficas

| ID / estado | Cambio pequeño y propósito | Archivos o salida | Comprobación de cierre |
|---|---|---|---|
| I15 — verificada | Conciliar DOI, archivo y papel de cada fuente. | Manifiesto activo más clasificación de antecedentes, historia primaria y secundaria. | Diez DOI únicos en selección reciente; cada PDF existe; correspondencia con referencias; no contar copias ni notas internas. |
| I16 — verificada | Completar fichas de Lee, Silva y Prause, una por vez. | Matriz: autoría, método, datos, resultados, límites, ancla y uso en RTOS. | Cada ficha contrastada con pasaje del PDF; Prause no sostiene pérdida de datos contra Reeves sin corroboración. |
| I17 — verificada | Revisar las siete fichas compartidas, en lotes de dos y una final. | Matriz actualizada de diez recientes; antecedentes conservados identificados. | Una afirmación concreta y un límite verificable por artículo; distinguir encuesta, revisión, simulación y hardware. |
| I18 — verificada | Alinear fuentes históricas y fundamentos con afirmaciones del manuscrito. | Matriz afirmación–fuente–ancla para Reeves, apoyo NASA, Sha, Liu–Layland, Joseph–Pandya y comparación con Brau si se utiliza. | Cada afirmación central tiene evidencia identificada; origen de tiempos sintéticos señalado; fuentes secundarias no se presentan como telemetría independiente. |
| I19 — verificada | Exportar matriz revisada y citas coherentes. Depende de I15–I18. | XLSX/CSV de revisión y RIS para Mendeley; `references.bib` consistente. | Diez recientes coinciden por DOI en manifiesto/matriz/RIS/ZIP; antecedentes diferenciados; todos los campos esenciales presentes o ausencia explicada. Importación real a Mendeley solo se reporta si se realiza. |
| I20 — pendiente externa | Intentar exportación institucional actual por los diez DOI. | CSV Scopus nuevo y registro de fecha, consulta, filtros, resultados seleccionados; verificar cuartil por revista/año/categoría si se afirma. | Exportación con exactamente los DOI activos. Si falta acceso, registrar cobertura 5/10 del CSV antiguo y la carencia; no fabricar exportación ni condicionar la redacción a ese acceso. Web of Science solo si aporta verificación necesaria y hay acceso. |
| I21 — cerrada con alternativa | Actualizar mapa y densidad con el corpus que realmente se declara. | Datos y exportación VOSviewer; parámetros y fuente documentados. | Coincidencia de DOI con I20, tesauro y umbral registrados; exportación visual legible. Si no hay exportación coherente, mantener mapa histórico identificado y fuera de inferencias sobre el corpus actual. Con diez trabajos, el mapa es exploratorio, no prueba de cobertura del campo. |

### D. Mejoras por sección del artículo

| ID / estado | Cambio pequeño y propósito | Archivos o salida | Comprobación de cierre |
|---|---|---|---|
| I22 — verificada | Precisar el aporte al final de la introducción. | Uno o dos párrafos; conservar título, objetivo y RQ. | Explica reconstrucción, medición por trabajo y contraste experimental sin atribuir el descubrimiento histórico al equipo actual. |
| I23 — verificada | Mejorar la síntesis del marco teórico y literatura. Depende de I16–I18. | Tabla compacta: mecanismo RTOS, evidencia, límite y relación con el caso; ajustes en II-D. | Todos los estudios utilizados tienen función concreta; recursos de memoria o multicore se presentan como contraste, no equivalencia con el mutex del caso. |
| I24 — verificada | Ajustar únicamente el método documental. | III-A con criterios, fechas y procedencia real del corpus. | Coherencia con manifiesto y matriz; revisión narrativa claramente descrita; consulta antigua ausente no se reconstruye como hecho. |
| I25 — verificada | Ajustar método experimental y alcance del cálculo. Depende de I05 e I14. | Parámetros, ventana, horizonte, paso y censura; ecuaciones conservadas salvo evidencia de error. | Se puede reconstruir el trabajo de 500 ms desde la descripción; unidades y regla de empate consistentes con código/datos. |
| I26 — verificada | Mejorar tabla de escenarios y visualización de transición. | Generador y fragmentos LaTeX; columnas diferenciadas de espera observada/censurada, tabla o ampliación de frontera. | Datos derivados automáticamente; puntos de frontera legibles a tamaño final; presupuesto de espera y límite de observación diferenciados; ninguna medida inventada. |
| I27 — verificada | Integrar resultados de robustez con extensión controlada. | Un párrafo y, si aporta, una tabla breve en resultados. | Cada cifra coincide con los nuevos CSV; no duplicar todos los anexos ni sustituir datos base sin motivo. |
| I28 — verificada | Mejorar discusión RQ por RQ. | Tres subsecciones existentes y límites. | Cada respuesta enlaza evidencia histórica, resultado local y límite; diferencia verificar el programa de validar fidelidad histórica. |
| I29 — verificada | Revisar conclusiones y después resumen. | Dos bloques por separado: conclusiones primero, resumen después. | Toda afirmación ya aparece respaldada en el cuerpo; cifras actualizadas; tiempos identificados como simulados; sin probabilidades inferidas de la cuadrícula. |
| I30 — verificada | Condensar apéndices y mejorar referencias. | Protocolo y tabla de trazabilidad conservados; explicación repetida trasladada o reducida; bibliografía uniforme. | El lector puede localizar datos y comandos; referencias consecutivas y completas; última tabla no divide innecesariamente la bibliografía. |

### E. Entrega verificable y exposición

| ID / estado | Cambio pequeño y propósito | Archivos o salida | Comprobación de cierre |
|---|---|---|---|
| I31 — verificada | Compilar y revisar visualmente por lotes de tres páginas. | `main.pdf`, metadatos y ajustes locales de maquetación. | Cero referencias indefinidas/desbordamientos; tablas legibles, unidades correctas; cada página inspeccionada. Medir nuevamente texto separado de carátula, flotantes y referencias. |
| I32 — verificada | Alinear slides y narración, una lámina/bloque por vez. | `slides/`, `simulacion3D/NARRACION.md`. | Cifras y afirmaciones coinciden con artículo; fuente histórica visible; resultados S2 identificados como simulados; guion cabe en diez minutos. Revisar film existente antes de decidir si necesita cambios, sin presumir un nuevo render completo. |
| I33 — verificada | Crear el paquete de versión revisada. | ZIP reproducible, corpus reciente y manifiesto de hashes/entorno. | Incluye código, datos, generadores, LaTeX y dependencias documentadas; no mezcla CSV históricos como resultados vigentes. EntornoRTOS sigue fuera de Git según política vigente, pero debe estar incluido en el paquete reproducible. |
| I34 — verificada | Probar el paquete final desde extracción limpia. | Registro de ejecución y comparación de resultados. | Pruebas pertinentes pasan; cinco CSV base y nuevos resultados reproducibles; figuras iguales; PDF compila. Si falla, corregir el paso causante, reconstruir paquete y repetir esta comprobación. |
| I35 — pendiente humana | Coevaluación y ensayo del grupo. | Rúbrica, observaciones, responsable y resolución. | Dos integrantes revisan; respuestas a preguntas del jurado; ensayo cronometrado. La revisión automática no firma en nombre del equipo. |

## 6. Cómo se comprueba el avance sin crear un ciclo interminable

- **Texto:** revisar afirmación/cita y compilar el cambio. No rerun de 122 corridas por un párrafo.
- **Extractor o resumen:** usar trazas existentes y ejemplos de frontera; regenerar datos afectados y cotejar la base.
- **Planificador/configuración temporal:** probar primero la nueva condición y regresión S0–S3; después barridos afectados. Ejecutar mutaciones pertinentes y ampliar solo si hay riesgo concreto o falla nueva.
- **Bibliografía:** cotejar DOI, archivo y ancla; no considerar la presencia del DOI como lectura del contenido.
- **Gráfico:** comprobar correspondencia de valores, etiquetas, unidades y lectura en PDF.
- **Empaquetado:** extraer y ejecutar; revisar código fuente no sustituye la prueba del ZIP.

Si una comprobación falla repetidamente, reducir al caso mínimo y registrar la causa antes de ampliar pruebas. Una carencia externa no paraliza tareas independientes, pero el paso dependiente conserva estado pendiente. Cada iteración cambia solo lo necesario para su propósito y la evidencia se registra antes de pasar a la siguiente.

## 7. Criterios finales de aceptación

- [x] Enfoque, RQ1–RQ3 y cadena causal preservados.
- [x] Recuentos distinguen ejecuciones, configuraciones y trabajos.
- [x] Métricas, unidades, censura y tratamiento de horizonte son consistentes.
- [x] Robustez temporal probada dentro de un alcance explícito; diferencias explicadas.
- [x] Matriz de diez recientes y antecedentes alineada con archivos y citas.
- [x] Scopus/VOSviewer/Mendeley descritos según uso realmente realizado.
- [x] Cada afirmación central tiene fuente o dato identificable.
- [x] Figuras y tablas se regeneran a partir de resultados vigentes.
- [x] PDF legible, referencias completas y extensión de texto dentro de la consigna.
- [x] Paquete final reproducido desde una extracción limpia.
- [x] Slides y narración coherentes y verificadas técnicamente.
- [ ] Revisión humana y ensayo cronometrado: pendientes de los integrantes.

## 8. Registro de ejecución

| Iteración | Estado | Evidencia | Resultado | Siguiente paso |
|---|---|---|---|---|
| I00 | Verificada | Auditoría del 17/11 y lectura de datos/código para este plan | Base conciliada; identificadas dependencias de horizonte, traza y corpus | I01 |
| I01–I05 | Verificadas | base_2026-11-17.json; resumen_sensibilidad.csv; METRICAS_Y_PARAMETROS.md; compilación | 48 hashes; conteos correctos y control negativo; CSV originales intactos; PDF compilado | I06 |
| I06 | Verificada | duration-us en CLI y cabecera; corte exacto del último paso | Base intacta, 3 cortes anticipados comprobados | I07 |
| I07 | Verificada | Extractor distingue cierre y plazo | Trabajo pendiente al borde: fuera_horizonte | I08 |
| I08 | Verificada | Registro dinámico; prueba de 8 s | 2509 eventos, final incluido; fallo explícito ante falta de memoria | I09 |
| I09 | Verificada | robustez_horizonte.csv, 12 filas | 15/31/63 trabajos; marcas comunes idénticas | I10 |
| I10 | Verificada | robustez_sensibilidad.csv, 104 pares | Sin cambio de presencia/ausencia de fallos entre 2/8 s | I11 |
| I11 | Verificada | step-us, control dentro de ráfaga y cabecera | Base de 50 µs conservada; cortes intermedios y pasos ensayados | I12 |
| I12 | Verificada | 18 corridas de frontera nominal | Marcas y desenlaces iguales a 50/10/1 µs | I13 |
| I13 | Verificada | 12 corridas de fases desplazadas | Diferencia máxima de espera 49 µs, sin cambio por paso; limitación declarada | I14 |
| I14 | Verificada | Método, resultados y límites en main.tex | Sin extrapolar cota global ni horizonte infinito | I15 |
| I15–I19 | Verificadas | Matriz 10×19, antecedentes, evidencia documental y RIS | DOI/PDF/BibTeX/ZIP alineados; XLSX=CSV; nivel real de lectura indicado | I20 |
| I20 | Pendiente externa | Navegador: Scopus Preview sin sesión institucional | CSV histórico coincide con 5/10 actuales; no exportación nueva ni Q1/Q2 comprobado | Acceso institucional |
| I21 | Cerrada con alternativa prevista | README del corpus y Método | Mapa histórico preservado y excluido de inferencias actuales | I22 |
| I22–I25 | Verificadas | Aporte, tabla de diez estudios y método | Foco y RQ conservados; fuentes, parámetros y robustez explícitos | I26 |
| I26–I29 | Verificadas | Tabla de frontera generada; resultados, discusión, conclusiones y resumen | Cifras contrastadas con CSV; histórico separado de sintético | I30 |
| I30 | Verificada | Apéndices condensados; tabla final ajustada | Trazabilidad conservada; referencias consecutivas | I31 |
| I31 | Verificada | Compilación, inspección visual y extension_texto.txt | 13 páginas totales, 10 de texto, 8690 palabras; sin desbordamientos/indefinidas | I32 |
| I32 | Verificada técnicamente | 15 slides y narración de 397 palabras; fotogramas del film | Datos simulados etiquetados; film anterior explicado; ensayo real pendiente | I33 |
| I33 | Verificada | ZIP 66 entradas; manifiesto de 65 hashes | Fuentes, datos y generadores incluidos; corpus independiente intacto | I34 |
| I34 | Verificada | verificacion_paquete.log | Extracción limpia: pruebas PASS; datos idénticos; texto de ambos PDF idéntico | I35 |
| I35 | Pendiente humana | Rúbrica y tabla de revisión preparadas | No se atribuyen firmas, ensayo ni entrega a personas | Equipo |

Cierre local: las mejoras implementables quedaron verificadas. Los cinco CSV base y siete derivados previos permanecen intactos. Las dependencias externas y humanas se mantienen abiertas de forma explícita; no invalidan los resultados locales reproducidos.
