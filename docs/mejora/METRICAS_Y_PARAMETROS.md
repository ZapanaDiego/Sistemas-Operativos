# Métricas y parámetros de la revisión

Las medidas locales proceden del modelo determinista; no son telemetría de vuelo.

| Magnitud | Definición | Unidad / interpretación |
|---|---|---|
| Liberación r | Activación de un trabajo identificado | µs absolutos |
| Solicitud q | Primer intento de adquisición | µs absolutos |
| Adquisición a | Obtención efectiva del mutex | Vacío si no se observó |
| Fin crítico u | Liberación tras notificación | µs absolutos |
| Finalización f | Trabajo completo | Vacío en cancelaciones |
| Espera W | a − q | 0 significa acceso inmediato |
| Tiempo bajo mutex L | u − a | Incluye interferencia superior; no es necesariamente costo CPU |
| Respuesta R | f − r | Solo para trabajos completos |
| Cota de espera | d − q, si sigue esperando al chequeo | Límite inferior, no duración completa |
| max_block_ms histórico | Tiempo transcurrido dentro de la llamada | Puede sumar espera, servicio y retorno tras recuperación |

S0/S2/S3 tienen esperas máximas 14/2/0 ms. Sus métricas históricas de llamada son 17/5/3 ms. S1 tiene tres esperas censuradas a 124,9 ms. Un vacío no equivale a cero. Los máximos de respuesta de trabajos completos no caracterizan los trabajos cancelados.

## Configuración nominal

| Tarea | Prioridad local | CPU | Período | Primera liberación | Recurso |
|---|---:|---:|---:|---:|---|
| bc_sched | 1 | 100 µs | 125000 µs | 125000 µs | Semáforo de activación |
| bc_dist | 3 | 3000 + 2000 µs | Activada por bus | 125000 µs | Mutex de notificación |
| med_1 | 4 | 3000 µs | 20000 µs | 0 | CPU |
| med_2 | 5 | 4000 µs | 25000 µs | 0 | CPU |
| med_3 | 6 | 5000 S0 / 150000 S1–S3 µs | 500000 µs | 0 | CPU |
| ASI/MET | 7 | 3000 µs de sección crítica | 500000 µs | 499000 µs | Mutex de select |

Menor número significa mayor prioridad. Los valores numéricos, costos y fases son sintéticos. La cadencia histórica del bus es 8 Hz; el modelo la abstrae en una liberación cada 125 ms y un plazo local de 125 ms. S0/S1 comparten mutex sin PIP; S2 comparte con PIP; S3 separa mutex sin PIP. La duración nominal es 2000000 µs y el paso máximo de CPU es 50 µs. sim_stop (prioridad 0) y t_exec (99) son auxiliares locales.

Fuentes de parámetros: entornoRTOS/include/config.h, src/scenario.c, src/flight_sw.c, src/rtos.c. Fuentes históricas: Reeves 1997/1999, citadas en main.tex.
