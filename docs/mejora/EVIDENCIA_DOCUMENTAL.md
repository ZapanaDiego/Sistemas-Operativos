# Matriz de afirmaciones y procedencia — 17/11/2026

Se conserva el enfoque RTOS y la jerarquía de fuentes. Las fichas del corpus reciente están en `fuentes/analisis_bibliografico/Matriz_revision_10_RTOS.xlsx`. Esta matriz complementa la tabla de trazabilidad del artículo y no declara una relectura íntegra de todos los antecedentes.

| Afirmación / uso | Fuente y ancla | Naturaleza y límite |
|---|---|---|
| Ciclo 1553 de 8 Hz; dependencias bc_sched/bc_dist/ASI-MET; fallo del lander | Reeves 1997, THE HARDWARE, THE SOFTWARE ARCHITECTURE y THE FAILURE; HTML local | Relato primario de participante; sin telemetría completa del vuelo. |
| Reinicio preserva datos en RAM si se mantiene alimentación; aplaza actividades restantes | Reeves 1997, THE FAILURE; Reeves 1999, párrafos sobre respuesta al reset | Prioridad sobre Prause §3.12; dos versiones del mismo informante, no corroboración independiente. |
| Diagnóstico en menos de 18 h y opción global para semáforos select | Reeves 1999, “In less than 18 hours” y “In the end, we modified…”; HTML local | Corrección histórica PIP; no justifica los tiempos sintéticos. |
| Aterrizaje y distinción lander/Sojourner | NASA, Mars Pathfinder, Key Facts y Sojourner; referencia nasa2017pathfinder | Página oficial verificada anteriormente; contextual, no descripción del fallo. |
| Prioridad temporal prestada a la poseedora y diferencia PIP/PCP | Sha, Rajkumar y Lehoczky (1990), IEEE TC 39(9), 1175–1185, DOI 10.1109/12.57058 | Fundamento teórico. En este turno se reconfirmó la referencia en la lista del coautor; no se obtuvo texto íntegro nuevo. |
| Modelo periódico y planificación de prioridad fija | Liu y Layland (1973), JACM 20(1), 46–61, DOI 10.1145/321738.321743 | Fundamento previamente verificado; no se deduce que el vuelo asignara prioridades por RM. Acceso DOI falló en este turno. |
| Interferencia en ventana y tiempo de respuesta | Joseph y Pandya (1986), The Computer Journal 29(5), 390–395; resumen editorial | Metadatos y resumen reconfirmados. La recurrencia específica del artículo es propia y se contrasta contra el programa. |
| Contrafactual con techo en AADL | Brau (2017), §VII.2, pp.132–140; ancla registrada en referencias | Antecedente modelado, no corrección histórica PIP ni datos de vuelo. No se hizo una nueva descarga. |
| Tiempos, prioridades numéricas, fases y umbral | Configuración C, marcas por trabajo y CSV de entornoRTOS; METRICAS_Y_PARAMETROS.md | Datos sintéticos propios; verificación de programa no equivale a validación temporal histórica. |

Fuentes de comprobación de este turno: [Oxford Academic, Joseph y Pandya](https://academic.oup.com/comjnl/article-abstract/29/5/390/486162), [CMU, publicaciones del coautor Rajkumar](https://www.cs.cmu.edu/~rajkumar/selected-papers.html). Las aperturas directas de los tres DOI clásicos fallaron; no se presentan como lectura íntegra realizada hoy.

La matriz reciente usa países de afiliación observados en los PDF; no infiere nacionalidad. Para los siete artículos compartidos se revisaron resumen, procedencia y alcance, conservando anclas de las fichas anteriores. Lee, Silva y Prause se contrastaron además con los pasajes usados en el manuscrito. El resto de contenido de las fichas históricas no se atribuye a una nueva comprobación exhaustiva.
