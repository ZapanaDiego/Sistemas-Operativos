# Revisión del informe y de la exposición

Informe sobre sistemas operativos de tiempo real e inversión de prioridades en el módulo de aterrizaje Mars Pathfinder.

- [x] Artículo IEEE con autoría y las tres preguntas de investigación.
- [x] Prioridades históricas relativas diferenciadas de niveles del simulador.
- [x] Resultados reproducibles por trabajo, prueba de empate, censura y análisis de sensibilidad.
- [x] Figuras y tablas generadas a partir de los datos.
- [x] Diez textos arbitrados en el ZIP 2022–2025 con manifiesto.
- [x] Diapositivas ajustadas a la versión de revisión.
- [x] Revisión técnica del 17/11: datos, robustez, bibliografía, PDF y paquete verificados; ver docs/mejora/CIERRE_2026-11-17.md.
- [ ] Dos integrantes revisan y firman la coevaluación. Registrar página, observación, propuesta y resolución.

| Indicador | Puntuación (1–5) | Evidencia u observación |
|---|---|---|
| Información suficiente y pertinente. | | |
| Explicación clara. | | |
| Dominio del tema. | | |
| Explicación sin depender de la lectura. | | |
| Organización y colaboración. | | |

## Guion de diez minutos

| Tiempo | Contenido |
|---|---|
| 0:00–0:55 | Presentar el lander, el problema temporal y las tres preguntas. |
| 0:55–3:55 | Proyectar el film con la narración actualizada. |
| 3:55–5:20 | Explicar por qué la tarea de prioridad alta no recibe CPU mientras espera el mutex. |
| 5:20–6:50 | Comparar S1 con S2 y mostrar cuándo se solicita y adquiere el mutex. |
| 6:50–8:15 | Distinguir espera censurada y tiempo de respuesta. Mostrar S3 y una fila de sensibilidad. |
| 8:15–9:25 | Explicar el cambio histórico de VxWorks y la abstracción del reset local. |
| 9:25–10:00 | Cerrar con las tres respuestas y su aporte al diseño de RTOS. |

## Preguntas para el ensayo

1. **¿Por qué ejecutan las tareas medias?** La tarea alta está bloqueada y la poseedora del mutex tiene prioridad inferior a las intermedias.
2. **¿Por qué S3 conserva 3 ms de CPU bajo el mutex?** Se retira la dependencia compartida y se conserva el trabajo de notificación.
3. **¿Qué significa 124,9 ms en S1?** Es el intervalo desde la solicitud hasta el chequeo, con la adquisición aún pendiente.
4. **¿Qué cambia entre 79,899 y 79,900 ms?** Con la fase nominal entra una liberación intermedia adicional y añade tres milisegundos de interferencia.
5. **¿La herencia garantiza cualquier plazo?** El protocolo reduce la interferencia intermedia. El trabajo pendiente y las prioridades superiores siguen contando.
6. **¿Qué diferencia al modelo del vuelo?** El vuelo usaba un computador y un bus completos e iniciaba una reinicialización real. El modelo conserva relaciones, costos sintéticos y un calendario reproducible.


## Cierre técnico y sesión de revisión pendiente

Artículo: 13 páginas totales, 10 de solo texto; 15 diapositivas. En el bloque de resultados explicar también que 52 configuraciones por modo conservaron el desenlace hasta ocho segundos; el ensayo de paso encontró diferencias de hasta 49 µs en fases no alineadas. La exposición puede seleccionar las diapositivas centrales y reservar la de fuentes para preguntas.

La narración del film tiene 397 palabras (~2:50 a 140 ppm más pausas); el ensayo real de diez minutos aún debe medirse. Antes del film, aclarar que la terminal representa una versión anterior del demo y que las cifras del artículo se miden por trabajo.

| Integrante revisor | Fecha | Página/lámina | Observación | Resolución | Firma |
|---|---|---|---|---|---|
| | | | | | |
| | | | | | |

No se atribuye participación, firma, ensayo ni coevaluación a ningún integrante sin registro suyo.
