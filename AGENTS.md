# AGENTS.md — Protocolo, contexto y guía maestra del proyecto

> **ESTADO DEL DOCUMENTO:** vivo y de actualización obligatoria.
> **LEER AL INICIAR. ACTUALIZAR AL CERRAR CADA TURNO.**
> Última actualización: 2026-11-24 · Carlos / Antigravity

**Mapa de lectura rápida**
- Agente nuevo: §8.1 (estado) → §3 (qué se investiga) → §7 (próximos pasos).
- Vas a redactar: §6.
- Vas a programar la simulación: §7.
- Vas a cerrar el turno: §9.

---

## 0. Regla de actualización obligatoria (R0)

`AGENTS.md` es el registro operativo del proyecto y la única fuente de verdad sobre su estado. Su objetivo principal es mantenerse actualizado: **todo agente que cree, modifique, mueva, renombre o elimine un archivo del repositorio debe actualizar este documento antes de cerrar su turno.**

La actualización mínima comprende:

1. Una fila nueva en la bitácora (§8.3) con fecha, agente, archivos afectados, cambio realizado y verificación.
2. La actualización del inventario de archivos (§8.4).
3. El ajuste de los checkboxes de la fase correspondiente (§8.2).
4. La actualización del estado general (§8.1): fase, próximo hito y bloqueos.
5. Si el cambio altera el alcance, la tesis, las preguntas de investigación, la estructura del artículo o el presupuesto de palabras, la actualización de §3 y §6.

Un turno que modifica archivos sin actualizar `AGENTS.md` se considera **incompleto** y debe corregirse antes de cualquier otra acción.

**Regla de conflicto:** si lo que dice este documento no coincide con lo que existe en disco, **prevalece el disco** y `AGENTS.md` debe corregirse de inmediato.

**Alcance:** leer archivos, ejecutar comandos de solo lectura o hacer experimentos que no dejan archivos no obliga a actualizar el inventario, pero sí a registrar la decisión en la bitácora si cambia el estado del proyecto. La regla aplica también a subagentes: el agente principal responde por que quede registrada su intervención.

---

## 1. Manifiesto y directrices para agentes de IA

Estás colaborando como co-investigador y asistente técnico en el **Trabajo Final del curso de Sistemas Operativos**, dictado por la **Mg. Maribel Molina Barriga** (Universidad La Salle, Arequipa).

### 1.1. Reglas críticas

1. **R0 — Actualización obligatoria.** Ver §0. No hay excepciones.
2. **Integridad académica y cero alucinaciones.**
   - Toda afirmación técnica, fecha, cifra o comparación debe estar sustentada en una fuente identificable.
   - Toda cita `\cite{key}` debe existir en `references.bib` con metadatos reales y verificables (autores, título, año, volumen, número, páginas, DOI).
   - Distinguir siempre **fuente primaria** (Reeves, NASA) de **fuente secundaria** (prensa, resúmenes, el `.docx` interno).
3. **Rigor de formato.**
   - IEEE dos columnas (`IEEEtran`), 5–10 páginas de **solo texto** (sin figuras, tablas ni referencias).
   - Equivalencia: ~800–1000 palabras por página IEEE; 5 páginas ≈ 4 000–5 000 palabras; 10 páginas ≈ 8 500–10 000.
   - El objetivo de este proyecto es una versión de revisión ampliada. La consigna mide páginas de solo texto, y el total del PDF incluye material adicional.
4. **Enfoque IMRyD.**
   - Introducción que justifica el problema; Método reproducible; Desarrollo que responde a las RQ; Discusión que contextualiza y reconoce límites.
   - Estilo impersonal o plural formal; pretérito en método y resultados; presente en hechos establecidos y conclusiones.
5. **Trazabilidad.**
   - Cada figura y tabla debe poder reconstruirse desde los datos de entornoRTOS/out/ o entornoRTOS/resultados/ o desde una fuente citada.
   - Los experimentos deben ser deterministas y reproducibles con un comando.

---

## 2. Marco académico y requisitos del trabajo final

### 2.1. Tópico definitivo

> **TÓPICO DEFINIDO (2026-11-02):** estudio de caso del fallo del RTOS **VxWorks** del módulo de aterrizaje **Mars Pathfinder** (aterrizaje el 4/7/1997; reinicios en los días posteriores), con **simulación de eventos discretos** de la inversión de prioridades.

Se enmarca en el tópico oficial **5. Sistemas operativos en plataformas especializadas — computación espacial**, con el eje técnico de **RTOS** que también cubre el tópico 2. El tema previo *FreeRTOS para IoT* quedó descartado como eje y su historial está en `docs/HISTORIAL.md`.

### 2.2. Entregables oficiales

1. **Investigación y corpus bibliográfico**
   - Bibliografía base (libros y manuales).
   - Mínimo **10 artículos arbitrados de los últimos 5 años**, directamente vinculados al tópico.
   - ZIP con los 10 artículos en PDF.
2. **Artículo científico IEEE**
   - Doble columna, 5–10 páginas de solo texto.
   - Secciones obligatorias: Resumen, Palabras clave, Introducción, Método, Desarrollo y Discusión, Conclusiones, Referencias.
   - Elaboración en entorno versionado para evidenciar trabajo colaborativo.
3. **Presentación**
   - PDF colaborativo, síntesis visual, diagramas y discusión crítica.
4. **Exposición**
   - Máximo 10 minutos + 5 minutos de preguntas.
   - 2 miembros elegidos al azar el día de la exposición.

### 2.3. Ponderación (20 puntos)

| Componente | Criterio | Puntos | Peso |
| :--- | :--- | :---: | :---: |
| Individual | Trabajo individual evidenciado en documentos compartidos / historial Git | 4.0 | 20 % |
| Grupal | Coevaluación de exposición y presentación (5 indicadores) | 4.0 | 20 % |
| Grupal | Artículo científico | 7.0 | 35 % |
| Grupal | Exposición | 5.0 | 25 % |
| **Total** | | **20.0** | **100 %** |

> Los contenidos de todos los artículos y exposiciones se evalúan en el examen final con peso **70 %**.

### 2.4. Cronograma y situación real

| Hito | Fecha oficial | Estado |
| :--- | :--- | :--- |
| Hito 1 — avance 40–50 % | 12/10/2026 | **Vencido**; no se registró entrega |
| Sorteo de expositores | 24/11/2026 | Pendiente |
| Entrega final (artículo + slides + ZIP) | 29/11/2026 | **Objetivo principal** |
| Exposiciones | 30/11, 01/12, 07/12/2026 | Pendiente |

La versión completa se preparó el 2026-11-16. La revisión del equipo y el calendario oficial de §2.4 rigen el cierre.

### 2.5. Rúbrica de coevaluación (4.0 pts)

1. La información de la presentación es suficiente y necesaria para entender el tema.
2. Las ideas expuestas fueron claras y facilitaron la comprensión.
3. Se evidencia que los presentadores conocen el tema.
4. Se evidencia que explican, más allá de leer.
5. La presentación evidencia organización y trabajo colaborativo.

---

## 3. Definición del proyecto: el fallo del RTOS de Mars Pathfinder

> **REAPERTURA DEL ALCANCE (2026-11-02):** el artículo IEEE vuelve a ser entregable activo, junto con el film 3D ya renderizado. El artículo es el núcleo de investigación; el film es difusión. La base empírica es `entornoRTOS/` (C11 + ensamblador), no el motor `sim/`. Se actualizan §3.8, §3.9, §6, §7, §8.1, §8.2, §8.3 y §8.4.

### 3.1. Objetivo general

Analizar cómo la planificación por prioridad fija, la sincronización y la supervisión del progreso interactuaron en el fallo del ordenador de vuelo del módulo de aterrizaje Mars Pathfinder. Combinar la reconstrucción de Reeves con un experimento determinista de carga, herencia y contención, y contrastar el plazo y la sensibilidad a parámetros sintéticos.

### 3.2. Objeto de estudio

No es "los RTOS" en general ni la misión completa. Es el comportamiento temporal del conjunto de tareas del software de vuelo durante el ciclo de bus 1553 a **8 Hz (125 ms)**, y en particular la interacción `select()` / `pipe()` / mutex que bloqueó a `bc_dist`.

### 3.3. Tesis

> El fallo no fue un error del planificador ni una pérdida de datos, sino una **inversión de prioridades no acotada**, habilitada por la configuración por defecto del mutex interno de `select()` y agravada por una carga de tareas medias superior a la prevista. El watchdog convirtió el incumplimiento de plazo en un reinicio: recuperó el sistema, pero no corrigió la causa. Habilitar la herencia de prioridad acotó el bloqueo y eliminó los reinicios.

### 3.4. Preguntas de investigación

- **RQ1.** ¿Cuál fue la causa raíz del fallo y qué condiciones del sistema la hicieron posible?
- **RQ2.** ¿Cómo se manifestó en la temporización del ciclo de 1553 y qué papel jugó el watchdog?
- **RQ3.** ¿Qué corrección se aplicó, por qué ataca la causa y qué evidencia demuestra que funcionó?

### 3.5. Contribuciones esperadas

- **C1.** Reconstrucción causal del caso con cadena de evidencia primaria.
- **C2.** Simulación reproducible que reproduce el fallo y su contrafactual.
- **C3.** Lecciones de diseño y verificación para RTOS actuales.

### 3.6. Alcance y límites

**Incluye:** el ordenador de vuelo del lander, VxWorks, las tareas `bc_sched`, `bc_dist`, `ASI/MET` y las tareas medias, el mutex de `select()`, el ciclo 1553 y el reset.

**No incluye:** la misión completa, el rover Sojourner como objeto del fallo, la física del aterrizaje, el protocolo 1553 detallado, caché/pipeline ni una emulación bit a bit de VxWorks.

### 3.7. Relación con el corpus de 10 papers

Los diez artículos **no son el objeto**: son el estado del arte que enmarca el caso y permite contrastar mecanismos actuales de RTOS. Se usan en §6.4, no como sustituto de la evidencia primaria. **Dong et al. (2020)** es el puente directo por su mecanismo de `priority-swapping`.

### 3.8. Productos entregables

**Activos (2026-11-02):** artículo IEEE (`main.tex`) y film 3D (`simulacion3D/`, MP4 1080p, 2:45–3:00). **Base empírica:** `entornoRTOS/` (S0–S3). **Complementarios:** slides, ZIP de los diez papers y `AGENTS.md`.

### 3.9. Criterios de éxito

**Activos:** artículo de 5–10 páginas de texto que responde RQ1–RQ3 con evidencia trazable; S0–S3 reproducibles en `entornoRTOS/`; film 1080p de 2:45–3:00; slides.

**Archivados:** motor S0–S5 en `sim/` (sustituido por `entornoRTOS/`).

---

## 4. Corpus de fuentes

### 4.1. Fuentes primarias del caso

| Fuente | Contenido | Uso | Estado |
| :--- | :--- | :--- | :--- |
| **Reeves, G. E. (1997-12-15).** *What really happened on Mars?* Correo técnico. `fuentes/Mars_Pathfinder_Reeves_1997_cuenta_original.html` | Arquitectura, tareas, prioridades, secuencia del fallo, diagnóstico y corrección | Fuente principal de RQ1 y RQ2 | Local, HTML |
| **Reeves, G. E. (1999-11).** *Priority Inversion: How We Found It, How We Fixed It.* Dr. Dobb's Journal. `fuentes/Mars_Pathfinder_Reeves_1999_diagnostico_y_correccion.html` | Traza, réplica, <18 h de diagnóstico, `semMCreate`, parche | Fuente principal de RQ3 | Local, HTML |
| **NASA.** *Mars Pathfinder.* https://science.nasa.gov/mission/mars-pathfinder/ | Aterrizaje 4/7/1997; Sojourner 6/7/1997; distinción lander/rover | Datos de misión | Web oficial |
| **NSSDC.** *Mars Pathfinder Project Information.* https://nssdc.gsfc.nasa.gov/planetary/mesur.html | Ficha técnica y cronología | Datos de misión | Web oficial |
| **Associated Press (1997-07-18).** *Pathfinder Glitch Found.* The Spokesman-Review | Reinicios y parche previsto para el sábado 19/7 | Corroboración secundaria de fechas | Prensa |
| `fuentes/Mars_Pathfinder_reinicios_1997.docx` | Síntesis interna en español (910 palabras) | **No citable**; solo notas de estudio | **Ausente en disco** (2026-11-07) |

> Las fuentes de Reeves son de 1997/1999 y no son arbitradas: **no cuentan** dentro de los 10 papers 2020–2025. Se citan como fuentes primarias del caso.

#### Fuentes secundarias adicionales localizadas (2026-11-07; estado por fuente)

| Fuente | Tipo y detalle | Uso recomendado | Límite / verificación |
| :--- | :--- | :--- | :--- |
| **Durkin, T. (1998).** *The Vx-Files: What the Media Couldn’t Tell You About Mars Pathfinder.* *Robot Science & Technology*, Issue 1, pp. 1–3. [PDF público](https://cpen432.github.io/resources/P4-mars.pdf) | Reportaje contemporáneo, construido a partir de la charla de David Wilner (Wind River) y declaraciones de Glenn Reeves (JPL). Describe VxWorks, el bus de información, la inversión de prioridades, las pruebas en réplica y el parche remoto; aclara que los datos ya recopilados no se perdieron. El PDF de 3 páginas está presente en `fuentes/P4-mars.pdf`; no se identificó quién lo incorporó. | Fuente secundaria de lectura rápida para explicar la cadena del incidente y situar a Sojourner en la misión. | No arbitrado ni escrito por el equipo; la secuencia se simplifica. Contrastar detalles de `pipe()`/`select()` con Reeves (1999). |
| **Prause, C. R.; Gerlich, R.; Gerlich, R. (2024).** *Fatal Software Failures in Spaceflight.* *Encyclopedia*, 4(2), 936–965. DOI: [10.3390/encyclopedia4020061](https://doi.org/10.3390/encyclopedia4020061) | Artículo de revisión arbitrado y de acceso abierto; §3.12 resume Pathfinder dentro de una revisión de fallos de software espacial. | Contexto académico comparativo, no reconstrucción técnica principal. | El apartado es breve y afirma que se perdió ciencia ya recopilada; esto contradice Reeves (1999), que dice que se preservaron los datos y se aplazaron las actividades restantes del día. No usar esa afirmación sin corroboración primaria. |
| **Pathan, R. M.** *Mars Pathfinder: Priority Inversion Problem.* Informe para un seminario sobre fallos de software. [PDF alojado en Chalmers](https://www.cse.chalmers.se/~risat/Report_MarsPathFinder.pdf) | Caso dedicado: explica la inversión de prioridades, identifica `bc_sched`, `bc_dist`, ASI/MET y tareas de prioridad media, y recorre bloqueo, deadline, watchdog, réplica, trazas y parche. | Mejor guía narrativa adicional para estudiar el orden de eventos y preparar la simulación. | No es artículo arbitrado ni evidencia independiente: declara que compila Reeves, Mike Jones y artículos de revista; algunas formulaciones simplifican el alcance de la opción de herencia. Usar Reeves para resolver discrepancias. |
| **Brau, G. (2017).** *Integration of the Analysis of Non-Functional Properties in Model-Driven Engineering for Embedded Systems.* Tesis doctoral, Universidad de Luxemburgo / ISAE-SUPAERO. [PDF](https://orbilu.uni.lu/bitstream/10993/30827/1/thesis_v2.1.pdf) | §VII.2, pp. 132–140: modelo AADL, conjunto de siete tareas, parámetros temporales y diagrama de ejecución que muestra el incumplimiento de deadline; ensaya una corrección con Priority Ceiling Protocol. | Referencia técnica para construir un modelo temporal reproducible y explorar un contrafactual. | El modelo es una abstracción y sus parámetros no son una traza del vuelo; el contrafactual PCP difiere de la corrección real, que habilitó Priority Inheritance en los semáforos de `select()`. No tratarlo como reconstrucción exacta del código VxWorks. |

> **Precisión del objeto del fallo:** los reinicios ocurrieron en el ordenador de vuelo del *lander* Pathfinder, no en el ordenador del rover Sojourner. Sojourner se comunicaba con la Tierra a través del lander, y su software de vuelo era independiente. Durkin es útil para explicar esa relación; NASA/JPL la confirma en [JPL Robotics](https://www-robotics.jpl.nasa.gov/what-we-do/flight-projects/pathfinder/).

### 4.2. Corpus científico

**Corpus activo de revisión (2026-11-16):** diez textos arbitrados de ediciones 2022–2025. El manifiesto fuentes/analisis_bibliografico/corpus_revision.csv identifica siete textos del conjunto original y tres incorporaciones (Lee et al., Silva et al. y Prause et al.). Dong, Serra y Minaeva permanecen como antecedentes. El ZIP de entrega usa el manifiesto activo. La tabla y las fichas siguientes conservan el corpus original y sus anclas. Los registros Scopus describen esa extracción inicial, no la selección de revisión.

#### Corpus original (2020–2025)

Metadatos verificados contra Crossref el 2026-11-02.

| # | Autores | Año | Revista | Vol (Núm): pp. | DOI | Cuartil | Uso |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| 1 | Serra, Ara, Fara, Cucinotta | 2021 | Journal of Systems Architecture | 118: 102210 | 10.1016/j.sysarc.2021.102210 | Q1 | Mecanismos de acceso a scheduling POSIX |
| 2 | He, Sun, Jiang, Lv, Lee, Guan | 2024 | Real-Time Systems | 60(2): 291–327 | 10.1007/s11241-024-09421-9 | Q2 | Recuperación de recursos en tareas paralelas |
| 3 | Akesson, Nasri, Nelissen, Altmeyer, Davis | 2022 | Real-Time Systems | 58(3): 358–398 | 10.1007/s11241-021-09376-1 | Q2 | Práctica industrial (encuesta, 120 profesionales) |
| 4 | Salman, Papadopoulos, Mubeen, Nolte | 2022 | Journal of Systems Architecture | 122: 102358 | 10.1016/j.sysarc.2021.102358 | Q1 | Tareas elásticas y reservas MPS |
| 5 | Farina, Gala, Cinque, Fohler | 2023 | Journal of Systems Architecture | 137: 102848 | 10.1016/j.sysarc.2023.102848 | Q1 | Aislamiento de memoria (Intel RDT/MBA) |
| 6 | Minaeva, Hanzálek | 2021 | ACM Computing Surveys | 54(1): 1–32 | 10.1145/3431232 | Q1 | Planificación periódica time-triggered |
| 7 | Dong, Jiang, Burns, Ding, Ma | 2020 | Journal of Systems Architecture | 107: 101774 | 10.1016/j.sysarc.2020.101774 | Q1 | Comunicación RTOS–GPOS y `priority-swapping` |
| 8 | De Oliveira, Casini, Lelli, Cucinotta | 2025 | IEEE Transactions on Computers | 74(8): 2608–2620 | 10.1109/TC.2025.3566908 | Q1 | Timerlat: latencia y observabilidad |
| 9 | Manjunath, Baunach | 2024 | Journal of Systems Architecture | 154: 103220 | 10.1016/j.sysarc.2024.103220 | Q1 | Verificación estática de código RTOS |
| 10 | Guasque, Aceituno, Balbastre, Simó, Crespo | 2022 | The Journal of Supercomputing | 78(12): 14703–14725 | 10.1007/s11227-022-04446-y | Q1/Q2 | Planificabilidad con contención |

**Notas de metadatos**
- **Minaeva:** publicación online 2021-03-05; número impreso 2022-01-31. Se usa **2021** de forma consistente y se anota el número impreso.
- **Akesson:** PDF local es el manuscrito aceptado; la paginación final es 358–398.
- **Timerlat:** PDF local es la versión de autor con cabecera de plantilla; los datos reales son **74(8): 2608–2620, 2025**.
- **Dong (2020):** si el corte se lee estrictamente como 2021–2026, queda fuera del corpus; se conserva como referencia complementaria y se justifica en el método.

### 4.3. Bibliografía base (pendiente de recuperar)

| Obra | Aporte | Estado |
| :--- | :--- | :--- |
| Silberschatz, Galvin, Gagne — *Operating System Concepts* (10.ª ed., 2018) | Procesos, scheduling, sincronización, inversión de prioridades | **Pendiente** |
| Stallings — *Operating Systems: Internals and Design Principles* | Concurrencia, semáforos, monitores, interbloqueos | **Pendiente** |
| Brookshear & Brylow — *Computer Science: An Overview* (12.ª ed.) | Contexto de arquitectura y capas | **Pendiente** |
| Libro de Linux | Kernel, VFS, memoria, interrupciones | **Pendiente** |
| Sha, Rajkumar, Lehoczky (1990) — *Priority Inheritance Protocols* | Fundamento teórico de PIP/PCP | Verificado por DOI 10.1109/12.57058 (Crossref, 2026-11-09) |
| Liu & Layland (1973) — *Scheduling Algorithms for Multiprogramming* | Fundamento RM/EDF | Verificado por DOI 10.1145/321738.321743 (Crossref, 2026-11-09) |
| Kopetz — *Real-Time Systems* | Fundamento de sistemas de tiempo real | **Pendiente de verificar** |

> El artículo vigente utiliza Sha, Liu–Layland y Joseph–Pandya como fundamentos teóricos. La recuperación de los manuales generales de esta tabla sigue pendiente; no implica ausencia de fundamento en la versión actual.

### 4.4. Fuentes metodológicas de la cátedra

Gastel & Day (2016); Slafer (2009); Wu (2011); Kumar (2023); LaPlaca, Lindgreen & Vanhamme; MVZ Córdoba (2010, 2011). Se usan para la estructura IMRyD, el título, el resumen y las palabras clave; no se citan como evidencia técnica.

### 4.5. Trazabilidad Scopus

- El CSV inicial conserva diez resultados: ocho pertenecen al corpus original y **cinco DOI coinciden con los diez del corpus vigente**.
- EID separados del conjunto original: `2-s2.0-85198027358` (Manjunath) y `2-s2.0-85127724315` (Guasque).
- 17/11/2026: el navegador disponible abrió Scopus Preview sin sesión institucional. Pendiente exportación coherente de diez registros y cuartiles por revista/año/categoría. No afirmar Q1/Q2 verificado para todo el corpus actual.
- Matriz vigente: `Matriz_revision_10_RTOS.xlsx` y CSV; diez fichas, tres antecedentes separados en XLSX. RIS vigente: `Mendeley_revision_10_RTOS.ris`, preparado pero no importado en cuenta.
- El mapa y densidad VOSviewer anteriores son históricos y quedan excluidos de inferencias del artículo actual; regeneración dependiente de una exportación coherente.

### 4.6. Mapa de explotación del corpus

Este apartado responde, para cada fuente, tres preguntas: **cómo sirve al artículo**, **en qué páginas están las partes relevantes** y **con qué prioridad debe usarse**. Es la herramienta de consulta obligatoria antes de redactar cualquier sección.

#### 4.6.1. Escala de prioridad y convenciones

| Prioridad | Significado | Uso esperado |
| :---: | :--- | :--- |
| **5** | Imprescindible: sostiene una RQ o una sección central; sin ella el argumento queda incompleto | Cuerpo central (III, IV) |
| **4** | Muy importante: sostiene una lección o un dato clave; se cita en el cuerpo | Introducción, discusión |
| **3** | Apoyo: refuerza el marco teórico o el estado del arte; es sustituible | Sección II |
| **2** | Contextual: corroboración puntual o dato de misión | Introducción, notas |
| **1** | No citable: notas internas de estudio | Ninguna sección |

**Convención de páginas:** se indica `p. impresa / PDF N`. Cuando la revista paginan el artículo desde 1 (JSA), ambos coinciden y se escribe solo `p. N / PDF N`. En Springer, IEEE TC y *The Journal of Supercomputing* la página impresa no coincide con la del PDF y se dan ambos valores. En las fuentes HTML (Reeves) no hay páginas: se usa el encabezado de sección como ancla.

**Estado de lectura:** `Completo` = leído íntegro; `Secciones clave` = leídas las partes que el artículo usa; `Datos` = solo se verificaron datos puntuales.

**Verificación:** todas las anclas se comprobaron con `pdftotext` y `pdfinfo` el 2026-11-02. Si se descubre una página nueva, se actualiza la ficha correspondiente (R0).

#### 4.6.2. Tabla maestra

| ID | Fuente | Prioridad | Estado | Cómo sirve al artículo | Páginas / anclas | Sección |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- |
| F01 | Reeves 1997 | **5** | Completo | Secuencia exacta del fallo, prioridades y reset | §"THE FAILURE" | IV-A, IV-B, IV-C |
| F02 | Reeves 1999 | **5** | Completo | Diagnóstico, corrección y parche | Párrafos "In less than 18 hours" y "In the end, we modified..." | IV-C |
| F03 | NASA | **4** | Datos | Aterrizaje, Sojourner y distinción lander/rover | Key Facts; Sojourner | I, III |
| F04 | NSSDC | **2** | Datos | Corroboración de fechas y masa | Launch/Arrival | I |
| F05 | AP 1997 | **2** | Datos | Fecha del parche (19/7) y reinicios | Párrafos 1–3 | I, IV-C |
| F06 | Dong et al. 2020 | **5** | Secciones clave | Antecedente sobre inversión de prioridades y `priority-swapping` | pp. 1, 4–6, 7–9 | II-C, IV-C, IV-E |
| F07 | Timerlat 2025 | **4** | Secciones clave | Observabilidad y descomposición de la latencia | pp. 2608, 2616–2618 | II-C, IV-E |
| F08 | Akesson et al. 2022 | **4** | Secciones clave | Brecha teoría-práctica (encuesta y quiz) | pp. 358, 367–371, 377–378, 385–391 | I, II-C, IV-E |
| F09 | ReTiF 2021 | **3** | Secciones clave | Acceso controlado al scheduling; configuración | pp. 1, 9–13, 15–16 | II-C, IV-E |
| F10 | Manjunath 2024 | **3** | Secciones clave | Verificación de código RTOS de bajo nivel | pp. 1, 3–10 | II-C, IV-E |
| F11 | Guasque et al. 2022 | **3** | Secciones clave | Cotas de planificabilidad con contención | pp. 14703, 14707–14723 | II-C |
| F12 | He et al. 2024 | **3** | Secciones clave | Trade-off garantía dura / recursos | pp. 291, 300–302, 318–322 | II-C, IV-E |
| F13 | Minaeva & Hanzálek 2021 | **3** | Secciones clave | Fundamento time-triggered y complejidad | pp. 1, 10, 15–22, 33–34 | II-A, II-C |
| F14 | Farina et al. 2023 | **3** | Secciones clave | Interferencia de memoria y aislamiento hardware | pp. 1, 3–12 | II-C, IV-E |
| F15 | Salman et al. 2022 | **2** | Secciones clave | Reservas y tareas elásticas | pp. 1–7 / PDF 1–7 | II-C |
| F16 | `Mars_Pathfinder_reinicios_1997.docx` | **1** | **Ausente en disco** | Notas internas; **no citable** | §1–§8 | Ninguna |

#### 4.6.3. Fichas detalladas

##### F01. Reeves, G. E. (1997-12-15). *What really happened on Mars?* — Prioridad 5

- **Qué es:** correo técnico del responsable del software de vuelo de JPL, escrito para corregir las versiones periodísticas del incidente.
- **Cómo sirve:** es la fuente primaria de RQ1 y RQ2. Describe la arquitectura, las prioridades, la secuencia exacta del bloqueo y la reacción del sistema.
- **Anclas:**
  - §"THE HARDWARE": VME, bus 1553, ciclo de 8 Hz.
  - §"THE SOFTWARE ARCHITECTURE": `bc_sched`, `bc_dist`, `ASI/MET`, ciclo t1–t5, uso de `select()`/`pipe()`.
  - §"THE FAILURE": mutex de `select()`, expropiación de `ASI/MET`, bloqueo de `bc_dist`, detección por `bc_sched`, reset.
  - §"HOW WE FOUND IT": traza, réplica de laboratorio, menos de 18 horas.
  - §"HOW WAS THE PROBLEM CORRECTED": opción de herencia de prioridad en `semMCreate`.
  - §"WHY DIDN'T WE CATCH IT BEFORE LAUNCH?": pruebas con el "mejor caso".
  - §"ANALYSIS AND LESSONS": lecciones sobre COTS y herramientas.
- **Claims citables:** `bc_sched` es la tarea de mayor prioridad (salvo `tExec`); `bc_dist` es la tercera; el ciclo es de 125 ms; el reset reinicializa hardware y software; los datos en RAM se conservan si no se pierde la alimentación; el fallo solo aparecía con `ASI/MET` activo y tareas medias cargadas.
- **Límite:** HTML sin paginación; no es un artículo arbitrado; no cubre el resto de la misión.
- **Sección destino:** IV-A, IV-B, IV-C.

##### F02. Reeves, G. E. (1999-11). *Priority Inversion: How We Found It, How We Fixed It.* — Prioridad 5

- **Qué es:** artículo de *Dr. Dobb's Journal* que amplía la cuenta de 1997 con el diagnóstico y la corrección.
- **Cómo sirve:** es la fuente primaria de RQ3. Explica la traza, la reproducción, la discusión interna y el parche.
- **Anclas (el HTML no tiene secciones; se citan párrafos):**
  - Párrafo "When the 'repeated reset problem'...": traza y reproducción en laboratorio.
  - Párrafo "In less than 18 hours...": aislamiento de `pipe()`/`select()`, diagnóstico y corrección.
  - Párrafo "The fix seemed straightforward...": opción de herencia en `semMCreate`.
  - Párrafo "In the end, we modified the global variable...": corrección, análisis de Wind River y pruebas.
- **Claims citables:** menos de 18 horas para reproducir y diagnosticar; la opción de herencia estaba desactivada por rendimiento; el cambio afectaba a todos los semáforos de `select()`; Wind River concluyó que el impacto era mínimo; la corrección resolvió el problema.
- **Límite:** HTML; versión resumida; no es arbitrado.
- **Sección destino:** IV-C.

##### F03. NASA. *Mars Pathfinder.* — Prioridad 4

- **Qué es:** página oficial de la misión.
- **Cómo sirve:** datos de contexto y la distinción entre el lander y el rover, necesaria para no atribuir el fallo a Sojourner.
- **Anclas:** *Key Facts* (aterrizaje 4/7/1997, Ares Vallis, fin de misión 27/9/1997); sección *Sojourner Rover* (despliegue el 5–6/7, sol 2).
- **Claims citables:** aterrizaje el 4 de julio de 1997; Sojourner rueda sobre la superficie el 6 de julio; el lander fue nombrado Carl Sagan Memorial Station.
- **Límite:** no describe el fallo del software.
- **Sección destino:** I, III.

##### F04. NSSDC. *Mars Pathfinder Project Information.* — Prioridad 2

- **Qué es:** ficha técnica de la NASA.
- **Cómo sirve:** corroboración de fechas y datos de la misión.
- **Anclas:** *Launch Date* (4/12/1996), *Arrival Date* (4/7/1997), párrafo del rover (6/7/1997, 05:40 UT).
- **Claims citables:** lanzamiento y llegada; el rover rueda el 6 de julio; masa del lander y del rover.
- **Límite:** no aporta al análisis del fallo.
- **Sección destino:** I.

##### F05. Associated Press (1997-07-18). *Pathfinder Glitch Found.* — Prioridad 2

- **Qué es:** nota de prensa contemporánea.
- **Cómo sirve:** ancla la fecha del parche y confirma que hubo varios reinicios.
- **Anclas:** titular y tres primeros párrafos.
- **Claims citables:** los ingenieros habían resuelto el problema el 17/7; el cambio se enviaría el sábado 19/7; dos reinicios habían retrasado el proyecto.
- **Límite:** fuente secundaria, sin detalle técnico.
- **Sección destino:** I, IV-C.

##### F06. Dong, P.; Jiang, Z.; Burns, A.; Ding, Y.; Ma, J. (2020). *Build real-time communication for hybrid dual-OS system.* — Prioridad 5

- **Qué es:** protocolo RTRG-RPC sobre TrustZone para un sistema dual-OS (RTOS en mundo seguro, GPOS en mundo normal).
- **Cómo sirve:** es el único artículo del corpus que aborda explícitamente la inversión de prioridades y propone un mecanismo concreto (`priority-swapping`) inspirado en herencia de prioridad. Es el puente entre Pathfinder y la literatura 2020–2025.
- **Anclas:**
  - `p. 1 / PDF 1`: abstract y contribuciones; menciona la reducción de la inversión de prioridades.
  - `pp. 4–6 / PDF 4–6`: diseño de RTRG-RPC; descomposición del tiempo de respuesta; `priority-swapping`.
  - `pp. 7–9 / PDF 7–9`: evaluación (latencia, UnixBench).
  - `p. 9 / PDF 9`: conclusiones y límites.
- **Claims citables:** el `priority-swapping` intercambia la prioridad de la tarea llamadora con la tarea contenedora del GPOS; el mecanismo reduce la inversión; el tiempo de respuesta se descompone en `T_I + T_SS1 + T_G + T_SS2 + T_R`.
- **Límite:** prototipo ARM/TrustZone; no es un RTOS clásico; no reproduce Pathfinder.
- **Sección destino:** II-C, IV-C, IV-E.

##### F07. De Oliveira, D. B.; Casini, D.; Lelli, J.; Cucinotta, T. (2025). *Timerlat: Real-Time Linux Scheduling Latency Measurements, Tracing, and Analysis.* — Prioridad 4

- **Qué es:** herramienta integrada en *mainline* Linux para medir y diagnosticar latencia de planificación.
- **Cómo sirve:** sostiene la lección de observabilidad: sin descomponer la latencia no se puede diagnosticar el fallo. Es el equivalente moderno de la traza de Pathfinder.
- **Anclas:**
  - `p. 2608 / PDF 1`: abstract; tres latencias (IRQ, hilo, usuario); integración en mainline desde 5.17.
  - `pp. 2609–2612 / PDF 2–5`: análisis de latencia y arquitectura.
  - `pp. 2616–2617 / PDF 9–10`: resultados; máximos de 4454/26223/26229 µs sin PREEMPT_RT y 58 µs con RT; 10 µs en aislamiento.
  - `p. 2618 / PDF 11`: conclusiones; sobrecarga despreciable frente a cyclictest.
- **Claims citables:** la latencia se compone de IRQ, hilo y usuario; la configuración (PREEMPT_RT + aislamiento de núcleos) reduce los máximos de decenas de milisegundos a decenas de microsegundos; la sobrecarga es despreciable.
- **Límite:** Linux/PREEMPT_RT, no VxWorks; no integra contadores de hardware.
- **Sección destino:** II-C, IV-E.

##### F08. Akesson, B.; Nasri, M.; Nelissen, G.; Altmeyer, S.; Davis, R. I. (2022). *A comprehensive survey of industry practice in real-time systems.* — Prioridad 4

- **Qué es:** encuesta a 120 profesionales de sistemas de tiempo real.
- **Cómo sirve:** mide la brecha entre investigación y práctica; justifica por qué el caso de 1997 sigue siendo relevante.
- **Anclas:**
  - `p. 358 / PDF 1`: abstract; 120 profesionales.
  - `pp. 367–371 / PDF 10–14`: resultados; uso de SO (78,43 % RTOS/microkernel, 55,88 % Linux, 37,25 % bare metal, 62,7 % varios SO).
  - `pp. 377–378 / PDF 20–21`: políticas de planificación (prioridad fija 56,25 %, cíclico/tabla 54,17 %, EDF 16,67 %).
  - `pp. 385–389 / PDF 28–32`: quiz; académicos 27 %, industria 35,1 %, azar 33,3 %.
  - `pp. 390–391 / PDF 33–34`: conclusiones.
- **Claims citables:** la mayoría usa RTOS y varios SO; la prioridad fija domina; EDF es minoritario; los académicos rinden por debajo del azar en el quiz; no hay "bala de plata".
- **Límite:** muestra no probabilística; PDF local es el manuscrito aceptado.
- **Sección destino:** I, II-C, IV-E.

##### F09. Serra, G.; Ara, G.; Fara, P.; Cucinotta, T. (2021). *ReTiF: A declarative real-time scheduling framework for POSIX systems.* — Prioridad 3

- **Qué es:** framework declarativo para acceder al scheduling de tiempo real de un GPOS POSIX sin privilegios.
- **Cómo sirve:** muestra que el acceso al scheduling es un recurso mediado y configurable; apoya la lección de que la configuración forma parte de la corrección temporal.
- **Anclas:**
  - `p. 1 / PDF 1`: abstract; API declarativa y plugins.
  - `pp. 9–12 / PDF 9–12`: modelo de control de acceso y políticas.
  - `p. 13 / PDF 13`: sobrecarga de IPC (~12 µs Intel, ~50 µs ARM).
  - `pp. 15–16 / PDF 15–16`: limitaciones (solo particionado; sin bloqueos, offsets ni dependencias; reutilización de TID).
  - `p. 16 / PDF 16`: conclusiones.
- **Claims citables:** permite acceso controlado a scheduling para aplicaciones sin privilegios; la sobrecarga es aceptable fuera de los bucles críticos; el framework no implementa análisis de bloqueo.
- **Límite:** POSIX/Linux; no VxWorks; modelo de tareas simplificado.
- **Sección destino:** II-C, IV-E.

##### F10. Manjunath, V.; Baunach, M. (2024). *A framework for static analysis and verification of low-level RTOS code.* — Prioridad 3

- **Qué es:** framework que reutiliza resultados de WCET/OTAWA para verificar código RTOS de bajo nivel.
- **Cómo sirve:** el fallo de Pathfinder vive en código de bajo nivel (sincronización, cambio de contexto); la verificación estática es una defensa complementaria a la herencia de prioridad.
- **Anclas:**
  - `p. 1 / PDF 1`: abstract; OTAWA y efectos de hardware.
  - `pp. 3–7 / PDF 3–7`: metodología; CFG, resultados intermedios, restricciones.
  - `pp. 7–8 / PDF 7–8`: casos AUTOSAR (context switch) y FreeRTOS (arranque en AURIX TriCore).
  - `pp. 9–10 / PDF 9–10`: evaluación; relación lineal moderada entre tiempo de verificación y espacio de estados.
  - `p. 10 / PDF 10`: conclusión.
- **Claims citables:** detecta dependencias de sincronización fallidas y posibles carreras; verifica comportamiento libre de efectos secundarios; el análisis escala de forma lineal moderada.
- **Límite:** no modela caché/pipeline completo; depende de la ISA; no es una herramienta de producción.
- **Sección destino:** II-C, IV-E.

##### F11. Guasque, A.; Aceituno, J. M.; Balbastre, P.; Simó, J.; Crespo, A. (2022). *Schedulability analysis of dynamic priority real-time systems with contention.* — Prioridad 3

- **Qué es:** dos cotas de planificabilidad basadas en `dbf` para prioridades dinámicas y contención en multicore.
- **Cómo sirve:** la contención es la forma general del fenómeno que en Pathfinder aparece como inversión; muestra cuánto pesimismo introduce la cota.
- **Anclas:**
  - `p. 14703 / PDF 1`: abstract; dos aproximaciones.
  - `pp. 14707–14709 / PDF 5–7`: modelo de tareas y contención.
  - `pp. 14710–14716 / PDF 8–14`: `dbf'` y `dbf''`.
  - `pp. 14717–14722 / PDF 15–20`: evaluación; FFDU cae al 10 % desde 8 núcleos; WFDU ronda el 100 %; Wmin es el allocator más preciso.
  - `p. 14723 / PDF 21`: conclusiones.
- **Claims citables:** `dbf''` reduce el pesimismo de `dbf'`; la elección del allocator cambia la planificabilidad; Wmin es el más preciso porque considera la interferencia.
- **Límite:** modelo sintético; no mide el kernel.
- **Sección destino:** II-C.

##### F12. He, Q.; Sun, Y.; Jiang, X.; Lv, M.; Lee, J.; Guan, N. (2024). *Real-time scheduling for parallel tasks with resource reclamation.* — Prioridad 3

- **Qué es:** asignación tipo escalera para tareas DAG paralelas, con perfilado offline y monitorización online.
- **Cómo sirve:** cuantifica el costo de la garantía dura: la asignación rectangular desperdicia recursos; la escalera recupera parte sin romper el plazo.
- **Anclas:**
  - `p. 291 / PDF 1`: abstract; 48,3 % máximo y 37,8 % medio.
  - `pp. 292–294 / PDF 2–4`: introducción; federated scheduling y desperdicio.
  - `pp. 300–302 / PDF 10–12`: asignación tipo escalera.
  - `pp. 318–322 / PDF 28–32`: evaluación.
  - `p. 322 / PDF 32`: conclusión; una sola tarea dura; mixed-criticality como trabajo futuro.
- **Claims citables:** la asignación escalera recupera hasta 48,3 % más recursos que SAN y 37,8 % en promedio; mantiene las garantías duras; se limita a una tarea dura.
- **Límite:** simulación; una sola tarea dura; no aborda bloqueo.
- **Sección destino:** II-C, IV-E.

##### F13. Minaeva, A.; Hanzálek, Z. (2021). *Survey on Periodic Scheduling for Time-Triggered Hard Real-Time Systems.* — Prioridad 3

- **Qué es:** revisión de planificación periódica para sistemas *time-triggered*.
- **Cómo sirve:** da el fundamento del enfoque TT y su complejidad; es el contrapunto al enfoque event-triggered de VxWorks.
- **Anclas:**
  - `p. 1 / PDF 1`: abstract; TT vs ET; notación de Graham; SMT.
  - `pp. 3–9 / PDF 3–9`: descripción y notación.
  - `p. 10 / PDF 10`: complejidad; NP-hard.
  - `pp. 15–22 / PDF 15–22`: soluciones (2D bin packing, ILP).
  - `pp. 33–34 / PDF 33–34`: conclusiones.
- **Claims citables:** la planificación TT es muy predecible pero la síntesis es NP-hard; la representación del problema y el tipo de recurso determinan la complejidad; SMT/ILP son las técnicas básicas.
- **Límite:** teoría; no un SO concreto; versión de autor con 45 pp. (paginación ACM 54(1):1–32).
- **Sección destino:** II-A, II-C.

##### F14. Farina, G.; Gala, G.; Cinque, M.; Fohler, G. (2023). *Enabling memory access isolation in real-time cloud systems using Intel's detection/regulation capabilities.* — Prioridad 3

- **Qué es:** detección y regulación de interferencia de memoria con Intel RDT (RPQ y MBA).
- **Cómo sirve:** muestra que la interferencia de hardware es otra fuente de fallo temporal y que el aislamiento se desplaza del scheduler al hardware.
- **Anclas:**
  - `p. 1 / PDF 1`: abstract; interferencia de memoria.
  - `pp. 3–5 / PDF 3–5`: enfoque; ocupación de la RPQ.
  - `pp. 6–11 / PDF 6–11`: experimentos; 1/5 y 1/6 del periodo de regulación; MBA 70/80/90; peor caso reproducible.
  - `p. 12 / PDF 12`: conclusiones.
- **Claims citables:** la ocupación de la RPQ detecta el número de núcleos que acceden a memoria; en el mejor caso basta 1/5 del periodo; solo ciertos retardos MBA limitan de forma significativa; el peor caso es reproducible.
- **Límite:** un Xeon de 2.ª generación; cargas sintéticas; no es un RTOS.
- **Sección destino:** II-C, IV-E.

##### F15. Salman, S. M.; Papadopoulos, A. V.; Mubeen, S.; Nolte, T. (2022). *Multi-processor scheduling of elastic applications in compositional real-time systems.* — Prioridad 2

- **Qué es:** scheduling de tareas elásticas bajo reserva MPS en multiprocesador.
- **Cómo sirve:** aporta el concepto de reserva y de variación de carga, útil para el marco de aislamiento temporal, pero tangencial al caso.
- **Anclas:**
  - `p. 1 / PDF 1`: abstract; Q1–Q4.
  - `pp. 1–3 / PDF 1–3`: modelo elástico y MPS.
  - `pp. 4–6 / PDF 4–6`: evaluación.
  - `p. 7 / PDF 7`: conclusión; mejor en promedio, sin ganar en el peor caso.
- **Claims citables:** el enfoque es comparable al estado del arte en promedio; en el peor caso ninguno domina; falta evaluación en sistema real.
- **Límite:** sin sistema real; no aborda inversión de prioridades.
- **Sección destino:** II-C.

##### F16. `Mars_Pathfinder_reinicios_1997.docx` — Prioridad 1

- **Qué es:** síntesis interna en español, 910 palabras, con secciones §1–§8.
- **Estado:** ausente en disco al 2026-11-07; no se pudo verificar el archivo.
- **Cómo sirve:** notas de estudio y contraste; **no es una fuente citable**.
- **Anclas:** §3 (tareas), §4 (secuencia), §5 (mecanismos), §6 (diagnóstico).
- **Claims citables:** ninguno; se cita a Reeves.
- **Límite:** secundario, sin paginación, mezcla resumen y interpretación.
- **Sección destino:** ninguna.

#### 4.6.4. Matriz de cobertura por sección

| Sección del artículo | Fuentes principales | ¿Cobertura suficiente? |
| :--- | :--- | :--- |
| I. Introducción | F01, F03, F05, F08 | Sí |
| II-A. RTOS y prioridad fija | **bibliografía base pendiente**, F13 | **No** |
| II-B. Inversión y PIP | **bibliografía base pendiente**, F01, F06 | **No** |
| II-C. Estado del arte | F06–F15 | Sí |
| III. Método | F01, F02, F03, F05, `entornoRTOS/` | Sí |
| IV-A. Por qué falló | F01, F02, F06 | Sí |
| IV-B. Cómo falló | F01, F06, `entornoRTOS/` S1 | Sí |
| IV-C. Cómo se solucionó | F02, F06, `entornoRTOS/` S2/S3 | Sí |
| IV-D. Validación | `entornoRTOS/` S0–S3 | Sí; S4/S5 pendientes |
| IV-E. Lecciones | F06, F07, F08, F09, F10, F12, F14 | Sí |
| V. Conclusiones | síntesis | Sí |

#### 4.6.5. Huecos y acciones

1. **Actualización 2026-11-17:** Sha, Liu–Layland y Joseph–Pandya ya sustentan el marco teórico del artículo. La recuperación de manuales generales continúa pendiente; la afirmación histórica de ausencia total de fundamento ya no corresponde a la edición vigente.
2. **Simulación implementada:** S0–S3, barrido y sensibilidad disponibles y reproducidos en 2026-11-17. Recuento corregido y robustez hasta ocho segundos y pasos de 50/10/1 µs verificada; diferencias y límites documentados.
3. **Dos EID fuera de Scopus:** no afecta al texto, pero sí a la trazabilidad. **Acción:** exportación única por DOI.
4. **VOSviewer inconsistente:** no usar la figura actual. **Acción:** rehacer o descartar.
5. **Fuentes secundarias:** F04, F05 y F16 no deben sostener afirmaciones técnicas por sí solas.

#### 4.6.6. Regla de uso

Antes de redactar una sección, el agente debe:

1. Consultar la matriz de cobertura (§4.6.4) y elegir las fuentes con prioridad 5, 4 o 3.
2. Usar el ancla exacta de la ficha; **no citar de memoria**.
3. Si una afirmación no tiene ancla, no se escribe.
4. Si se descubre una página nueva o un claim nuevo, actualizar la ficha y la bitácora (R0).
5. No usar F16 como fuente; no usar F04/F05 como evidencia técnica.

---

## 5. Archivos y compilación

- main.tex y references.bib contienen el artículo y sus fuentes. main.pdf es la edición de revisión.
- entornoRTOS/ contiene C11, ensamblador x86-64, pruebas, trazas y datos. Su código, datos y procedimiento se distribuyen en docs/reproduccion_rtos.zip. El motor sim/ fue sustituido.
- docs/rtos/ conserva las tablas y datos de figuras generados automáticamente.
- slides/presentacion.tex y slides/presentacion.pdf contienen la exposición.
- simulacion3D/ conserva la producción visual y narración.

Para reproducir, usar make -C entornoRTOS evidence. Para compilar el artículo, ejecutar ./build.sh desde la raíz con pdfLaTeX, BibTeX, PGFPlots y texcount.

## 6. Diseño del artículo

### 6.1. Título y tesis

*Análisis técnico de sistemas operativos en tiempo real: inversión y herencia de prioridad en el módulo Mars Pathfinder.* Se mantienen RQ1–RQ3. El argumento distingue el orden de prioridades en vuelo, la numeración del modelo y el efecto de las tareas medias sobre una poseedora de prioridad baja.

### 6.2. Estructura y extensión

Edición final sin carátula en dos columnas IEEE (`2026-11-24`), con **11 páginas totales** en [main.pdf](file:///home/diego/Documentos/SistemasOperativos/investigacion/main.pdf) y **7.983 palabras de texto** según `texcount -inc` (~9,4 páginas de solo texto, dentro del rango reglamentario de 5–10 páginas). La portada institucional quedó respaldada en `docs/caratula_lasalle.tex`. Se eliminaron los 19 subtítulos (`\subsection`) para que todas las secciones principales (Introducción, Marco teórico y trabajos relacionados, Método, Desarrollo y resultados, Discusión y Conclusiones) entren directo con su párrafo; se conservan los apéndices A–C con protocolo, guía causal y matriz de evidencia. Se redactó en primera persona plural natural y vocabulario común manteniendo los tecnicismos propios de SO.

### 6.3. Figuras, tablas y procedencia

Las tablas de escenarios, eventos, sensibilidad y frontera proceden de los cinco CSV base. Se añaden un resumen único y tres CSV de robustez. La tabla de literatura es una síntesis documental de los diez artículos citados. La figura de despacho se genera desde eventos SWITCH. La figura de carga muestra mediciones, censura y punto fijo. El generador está en entornoRTOS/tests/figuras.py y sus salidas en docs/rtos/.

### 6.4. Integridad factual

Atribuir el fallo al ordenador del lander. Distinguir la cadencia del bus de la ventana real de cada tarea. Atribuir a Reeves el mecanismo histórico y la corrección. El simulador usa prioridades numéricas y tiempos sintéticos. Etiquetar como censura la falta de adquisición al chequeo. El reset local cancela el trabajo y conserva los contextos.

## 7. Simulación y cierre

- S0 (5 ms, PIP desactivada, mutex compartido) completa 15/15. S1 (150 ms, desactivada, compartido) completa 12/15 y registra tres esperas censuradas a 124,9 ms. S2 (misma carga, PIP activada) completa 15/15 y registra 2 ms de espera máxima. S3 (misma carga con mutex separados) completa 15/15 y no registra espera.
- Barrido: 28 ejecuciones. El cambio nominal ocurre entre 79,899 y 79,900 ms. Sensibilidad: 122 ejecuciones, con 61 pares de corridas que representan 52 configuraciones distintas por modo (20 distintas con incumplimiento en S1; 26 filas con incumplimiento). Tres casos de frontera verifican el criterio de empate.
- Horizonte y paso configurables: 2 s y 50 µs por defecto. Pruebas a 2/4/8 s y 50/10/1 µs; diferencias de espera de hasta 49 µs en los desfases seleccionados, sin cota global. Registro dinámico verificado con 2509 eventos.
- Datos y figuras, incluida robustez, se regeneran con make -C entornoRTOS clean robustez. Los datos y el informe de medición anteriores se preservan como historia del proyecto.
- Próximo paso: revisión por integrantes, ensayo de exposición y entrega oficial según §2.4.

## 8. Estado actual, checklists, bitácora e inventario

### 8.1. Estado general

**ESTADO VIGENTE — 2026-11-24 · Reestructuración IEEE sin carátula ni subtítulos y voz grupal natural.** Aplicadas las 7 iteraciones aprobadas: retirada y respaldada la carátula en `docs/caratula_lasalle.tex`; título actualizado con dos puntos; Resumen reestructurado según pauta docente en voz grupal; eliminados los 19 `\subsection` (párrafo entra de frente en todas las secciones); pasivas robóticas y términos duros convertidos a primera persona plural y vocabulario común. Artículo validado con `./build.sh`: **11 páginas totales, 7.983 palabras de texto, 0 errores, 0 referencias indefinidas y 0 overfull**. Próximo hito: revisión final del equipo, ensayo cronometrado y entrega oficial.

**2026-11-17 · cierre de mejoras locales.** I01–I19 y I22–I34 verificadas; I21 cerrada con alternativa histórica. Artículo 13 páginas/10 de solo texto/8.690 palabras, 22 referencias; 15 slides. Horizonte y paso configurables, trazas completas, 104 pares de sensibilidad y 30 corridas de paso comprobados. Matriz de diez fichas y RIS coherentes con PDF/DOI/ZIP. Paquete de 66 entradas reproducido en extracción limpia, datos y texto de ambos PDF idénticos. Próximo hito: revisión del equipo, ensayo cronometrado y entrega. Dependencias abiertas: Scopus institucional/cuartiles (I20), mapa vigente condicionado a esa exportación, importación Mendeley y coevaluación/ensayo humanos (I35). No bloquean el cierre técnico local. Registro completo: `docs/mejora/CIERRE_2026-11-17.md`. Las entradas siguientes son historia de etapas anteriores.

**2026-11-17 · ejecución I01–I05.** Registrados 48 hashes de referencia; añadido resumen reproducible de sensibilidad y corrección del artículo (52 configuraciones por modo; 20 fallidas S1); diccionario de métricas y tabla de parámetros disponibles. Compilación correcta, 8.321 palabras; datos originales intactos. Próximo paso I06, horizonte configurable. I06–I35 pendientes; no se declara completo el plan.

**2026-11-17 · Codex — plan de mejora solicitado.** Preparado `docs/PLAN_MEJORA_ITERATIVO_2026-11-17.md`: I00 (lectura y conciliación de base) verificada, I01–I35 pendientes, con cambios pequeños, dependencias, comprobación y corrección antes de avanzar. Se conserva explícitamente enfoque RTOS/VxWorks/Pathfinder, tesis y RQ1–RQ3. Revisados CSV experimentales/bibliográficos, tres XLSX, cuatro trazas y dependencias de implementación. Matrices contienen siete de diez DOI activos; exportación Scopus inicial coincide con cinco. Horizonte y extractor están fijados en 2 s; registro estructurado tiene límite de 2048 eventos: atenderlos antes de ampliar pruebas. Próximo paso I01, referencia de versión; después correcciones y verificaciones según plan. Este turno solo prepara el plan, sin editar artículo ni experimentos. Acceso institucional y coevaluación humana son dependencias identificadas, no bloquean el trabajo local.

**2026-11-17 · Codex — auditoría de jurado.** Artículo revisado íntegramente, PDF inspeccionado y paquete reproducido en copia temporal. Dictamen: defendible para el curso con correcciones; pendiente corregir en el manuscrito la equiparación de 61 corridas con 61 configuraciones únicas (son 52 por modo), justificar horizonte y reforzar comparación bibliográfica. Las cinco tablas CSV y siete archivos de figuras/tablas se regeneraron idénticos. Compilación correcta, 12 páginas totales y 9 de texto sin carátula/flotantes/bibliografía. Informe en `docs/AUDITORIA_JURADO_2026-11-17.md`. Próximo hito: resolver observaciones y coevaluación humana. No se modificaron el artículo ni los experimentos. Las entradas fechadas anteriores conservan historia; para estado vigente prevalece esta actualización.

**2026-11-16 · Codex.** Informe ampliado listo para revisión interna, con 12 páginas totales y 8.292 palabras por texcount. Simulación, visualización, bibliografía, slides y paquetes verificados. Joseph y Pandya constan como autores en Oxford Academic. El siguiente hito es la coevaluación y el ensayo del grupo. Quedan pendientes la revisión humana y, si se solicita para la entrega, una exportación institucional unificada de Scopus para el corpus revisado.

**Actualización 2026-11-15 (OpenCode, DeepSeek V4.1 Flash):**

- **Título:** *Sistemas de tiempo real (RTOS): análisis técnico de la inversión de prioridades en Mars Pathfinder*.
- **Resumen:** 219 palabras, 0 citas; 6 palabras clave específicas.
- **Estructura:** I–VI, con V. Discusión (H1–H3) y VI. Conclusiones.
- **Métricas:** 6.700 palabras; 10 páginas totales; 20 referencias; 14 DOI visibles; 0 overfull; 0 referencias indefinidas.
- **Sistematización:** hoja `09_Sistematizacion` de `Matriz_Fuentes_15.xlsx`; 15 fuentes, 17 columnas, 0 campos clave vacíos.
- **Próximo hito:** revisión por dos integrantes con la rúbrica y slides.
- **Bloqueos:** autoría completa de Joseph & Pandya pendiente; bibliografía base ausente; 2 EID fuera de Scopus.

**Actualización 2026-11-09 (OpenCode, Claude Haiku 5.5):**

- **Fase actual:** Fase 4, redacción completa del borrador de `main.tex` con las cifras del barrido y del cálculo analítico. Compila en 8 páginas, 0 referencias indefinidas y 0 *overfull*. Conteo de texto: 4.949 palabras (texcount), por debajo del presupuesto de §6.2; se prefirió no rellenar el texto.
- **Cambio de alcance:** ninguno; §3 y §6 se mantienen. La figura de barrido y la Tabla de validación pasan a depender de `entornoRTOS/`; §6.3 queda actualizado.
- **Hallazgo nuevo:** la espera de `bc_dist` en S1 coincide con la recurrencia de tiempo de respuesta (Joseph & Pandya, 1986). El umbral de `med_3` queda entre 79 y 80 ms; la predicción se verificó en copia temporal.
- **Correcciones de texto aplicadas:** atribución a Reeves (antena y CPU, retirada); comillas de prensa verificadas (``software glitch'' en Durkin; ``software problem'' en AP); «primer robot autónomo» sustituido por «primer robot móvil» según NASA; UNWIND en la secuencia; bloqueo censurado; tiempos de fin de sección crítica y de distribución.
- **Verificación de referencias:** Liu & Layland (1973), Sha et al. (1990) y Prause et al. (2024) confirmados por DOI (Crossref). Joseph & Pandya (1986) confirmado por DOI, pero Crossref lista solo a Joseph como autor; **pendiente de verificar la autoría completa** antes de la entrega.
- **Próximo hito:** revisión del texto por dos integrantes con la rúbrica de coevaluación, y cierre de cifras con la trazabilidad de §8.3 del `entornoRTOS/AGENTS.md`; después, slides.
- **Bloqueos:** bibliografía base sigue ausente (no es necesaria con las referencias actuales); 2 EID fuera de Scopus; VOSviewer inconsistente.
- **Git:** cambios sin confirmar en `main.tex`, `references.bib`, `AGENTS.md` y en `entornoRTOS/` (excluido de Git).

**Actualización 2026-11-07 (OpenCode; estado base del proyecto revisado el 2026-11-02):**

- **Tópico:** fallo del RTOS de Mars Pathfinder; artículo + reconstrucción visual.
- **Reapertura del artículo (2026-11-02):** el artículo IEEE vuelve a ser entregable activo, junto con el film 3D. La base empírica es `entornoRTOS/`; el motor `sim/` queda archivado.
- **Mapa de fuentes:** §4.6 es la base factual del artículo (16 fichas con anclas verificadas).
- **Fase actual:** Fase 4 (borrador completo; revisión pendiente). Borrador: **5.221 palabras**, **8 páginas**, **16 referencias**, 0 errores. Fase 3 completada en `entornoRTOS/`; Fase 6 (film) completada.
- **Próximo hito:** revisión de contenido, integración de la matriz en II-C/II-D, recuperación de la bibliografía base y ajuste de página; después, slides.
- **Bloqueos:** bibliografía base ausente (Silberschatz, Stallings); 2 EID fuera de Scopus; VOSviewer inconsistente.
- **Plantilla:** `main.tex` activo; carátula, título, resumen y keywords actualizados.
- **Git:** repositorio con historial; `entornoRTOS/` y `simulacion3D/` excluidos del índice el 2026-11-05 (siguen en disco). El historial anterior aún contiene sus blobs; para un GitHub sin ellos habría que reescribir la historia.
- **Riesgo principal:** cumplir 5–10 páginas de solo texto y recuperar la bibliografía base antes del 29/11.
- **Búsqueda adicional (2026-11-07):** localizados Durkin (1998), Prause et al. (2024), el informe dedicado de Pathan y la tesis de Brau (2017). El PDF de Durkin está presente en `fuentes/P4-mars.pdf` (procedencia no identificada); Pathan está en `fuentes/Report_MarsPathFinder.pdf`; Brau sigue en línea y no se descargó. Reeves sigue siendo la evidencia técnica principal.
- **Matriz de fuentes (2026-11-07):** creada `fuentes/analisis_bibliografico/Matriz_Fuentes_15.xlsx` con 10 hojas, 15 fuentes planeadas (10 RTOS + 4 Pathfinder + 1 nota interna) y 45/45 validaciones PASS. La nota interna `.docx` no está en disco; el conteo real es 14 fuentes / 15 archivos.

### 8.2. Checklists

- [x] I01–I05 ejecutadas: referencia, resumen único, corrección del texto, métricas y parámetros.

- [x] Plan detallado de mejora conservando enfoque (2026-11-17): I00 verificada.
- [x] I01–I14: datos y robustez verificados.
- [x] I15–I19: matriz, procedencia y RIS alineados; I21 cerrada con mapa histórico fuera de inferencias.
- [ ] I20: exportación institucional actual y verificación de cuartiles; importación real Mendeley pendiente.
- [x] I22–I30: mejoras por sección verificadas.
- [x] I31–I34: PDF, slides, narración y paquete verificados técnicamente.
- [ ] I35: coevaluación y ensayo reales por el equipo.

- [x] Línea base reproducida y contrastada con la implementación de revisión.
- [x] Instrumentación por trabajo, ruta de escritura, prueba de empate y sensibilidad.
- [x] Corpus arbitrado de diez textos y ZIP por año de edición.
- [x] Artículo y slides compilados. Guion, banco de preguntas y rúbrica disponibles.
- [x] Paquete probado desde una extracción limpia.
- [ ] Coevaluación y ensayo por integrantes.
- [ ] Entrega del curso.

> **Nota 2026-11-02:** las fases 3 y 4 se reactivan. La simulación se implementó en `entornoRTOS/` (S0–S3); la redacción del artículo es la fase activa. La Fase 6 (film) está completada y pasa a difusión.

#### Fase 0 — Reset y plantilla (completada)
- [x] Eliminación del desarrollo FreeRTOS/IoT y auxiliares.
- [x] Conservación de `IEEEtran.cls`, `IEEEtran.bst`, logo, `build.sh`, `Makefile`.
- [x] `main.tex` como esqueleto IEEE con carátula.
- [x] `references.bib` vacío con plantilla.
- [x] `AGENTS.md` actualizado al reset.

#### Fase 1 — Definición del proyecto (completada 2026-11-02)
- [x] Tema: fallo del RTOS de Mars Pathfinder.
- [x] Objetivo, tesis y RQ1–RQ3.
- [x] Contribuciones C1–C3 y criterios de éxito.
- [x] Estructura del artículo y presupuesto de palabras.
- [x] Regla R0 e inventario.
- [x] Actualizar carátula, `\title`, abstract y keywords en `main.tex`.

#### Fase 2 — Corpus (completada salvo pendientes)
- [x] 10 PDFs 2020–2025 en `fuentes/`.
- [x] Matriz XLSX/CSV y ZIP del corpus.
- [x] Fuentes primarias de Pathfinder (2 HTML); nota interna `.docx` ausente en disco al 2026-11-07.
- [x] EID de los 10 identificados.
- [x] Mapa de explotación del corpus (§4.6) con prioridades, páginas clave y matriz de cobertura.
- [x] Matriz de extracción de las 15 fuentes (`Matriz_Fuentes_15.xlsx`): 10 RTOS + 4 Pathfinder + 1 nota interna; 45/45 validaciones PASS.
- [ ] Recuperar bibliografía base (Silberschatz, Stallings, etc.).
- [ ] Exportación Scopus única de los 10.
- [x] Registrar los 10 en `references.bib` con metadatos completos.
- [ ] Rehacer o descartar la figura de VOSviewer.
- [ ] Evaluar si incorporar el informe de Pathan y el modelo de la tesis de Brau como fuentes complementarias del caso.

#### Fase 3 — Simulación (completada en `entornoRTOS/`)
- [x] Entorno C11 + `switch.S` con scheduler, mutex, `select()` y watchdog.
- [x] S0–S3 verificados (`make test` PASS; S0 0, S1 3, S2 0, S3 0).
- [x] Trazas y visualizador de eventos.
- [x] S4: barrido de `med_3` (11 valores) con cálculo analítico y verificación de 79/80 ms (2026-11-09).
- [x] Sensibilidad a sección crítica, períodos y fase implementada el 2026-11-16; reproducción comprobada el 2026-11-17. Conteo corregido: 52 configuraciones por modo, 20 fallidas en S1.

#### Fase 4 — Redacción (borrador completo)
- [x] Estructura, tesis y RQ definidas.
- [x] Introducción y marco teórico.
- [x] Desarrollo (por qué / cómo / solución) y validación.
- [x] Discusión y Conclusiones.
- [x] Resumen y keywords.
- [x] Extensión vigente comprobada (2026-11-17): 8.690 palabras, 13 páginas totales; compilación de solo texto: 10 páginas, incluidos resumen y apéndices.
- [x] Cifras del artículo trazadas a `entornoRTOS/` (barrido, analítico, trazas, mutaciones, cobertura).
- [x] Discusión por hipótesis H1–H3 con comparación bibliográfica.
- [x] DOI visibles en `main.bbl` (14).
- [x] Sistematización en `Matriz_Fuentes_15.xlsx`, hoja `09_Sistematizacion` (15 fuentes, 17 columnas).
- [x] Título, resumen (219 palabras, 0 citas) y 6 keywords alineados con la recomendación docente.
- [ ] Revisión del texto por dos integrantes con la rúbrica de coevaluación.
- [x] Autoría Joseph y Pandya confirmada en Oxford Academic (2026-11-16; reconfirmada 2026-11-17).
- [x] Auditoría de jurado y reproducción del paquete (2026-11-17): informe en `docs/AUDITORIA_JURADO_2026-11-17.md`.
- [ ] Resolver hallazgos H1–H8 del informe; prioridad al recuento de sensibilidad, horizonte y contribución.

#### Fase 5 — Presentación (adaptada: exposición con el film)
- [x] Slides en PDF (`slides/presentacion.pdf`, 13 páginas).
- [ ] Guion de 10 minutos y banco de preguntas.
- [ ] Ensayo de los 5 indicadores de coevaluación.
- [ ] ZIP final y entrega del 29/11.

#### Fase 6 — Film 3D (completada)
- [x] Crear `simulacion3D/AGENTS.md` con el contrato local.
- [x] Implementar `entornoRTOS/` y verificar S0–S3 con `make test`.
- [x] Escribir `simulacion3D/STORYBOARD.md` con los 15 planos.
- [x] Escribir `simulacion3D/NARRACION.md`.
- [x] Construir animatic de 15–20 s.
- [x] Modelar terreno, lander, rover y ciudad de tareas.
- [x] Animar los 15 planos.
- [x] Generar texturas de código/terminal desde `entornoRTOS/`.
- [x] Render de prueba y medición de tiempo (escena base de I0).
- [x] Draft de revisión: animatic 720p + previews 480p.
- [x] Render final 1080p y MP4.
- [x] Actualizar `AGENTS.md` global y hacer commit.

### 8.3. Bitácora

| Fecha | Agente | Archivos afectados | Cambio | Verificación |
| :--- | :--- | :--- | :--- | :--- |
| **2026-11-24** | Carlos / Antigravity | `main.tex`, `main.pdf`, `docs/caratula_lasalle.tex`, `docs/rtos/literatura.tex`, `AGENTS.md` | Ejecutado plan de 7 iteraciones: carátula respaldada y retirada de `main.tex`, nuevo título IEEE con dos puntos, nuevo Resumen según indicaciones docentes en voz grupal, eliminación de los 19 `\subsection` (párrafo entra de frente), conversión de pasivas robóticas a 1.ª persona plural y vocabulario común, y ajuste de flotantes antes de Referencias. | `./build.sh` PASS (11 páginas totales, 7.983 palabras de texto, 0 errores, 0 citas/referencias indefinidas, 0 overfull); `grep titlepage`=0, `grep subsection`=0; inspección visual de las 11 páginas de `main.pdf` OK. |
| **2026-11-22** | Carlos / Antigravity | `main.tex`, `docs/rtos/literatura.tex`, `main.pdf`, `AGENTS.md` | Humanización integral del texto y reemplazo de giros rebuscados, legales y de «voz de máquina» (§3.1–§3.8 y glosario §4) manteniendo tecnicismos legítimos de SO e Ingeniería de Software. | `./build.sh` PASS (13 páginas, 8.446 palabras de texto, 0 errores, 0 overfull, citas y referencias completas). |
| **2026-11-22** | Antigravity | `main.tex`, `main.pdf`, `AGENTS.md` | Reemplazo de todas las ocurrencias de la palabra «corpus» por «conjunto de artículos» en `main.tex` a solicitud del usuario. | `grep -in "corpus" main.tex` = 0; `./build.sh` PASS (13 páginas, 8.690 palabras, 0 errores). |
| **2026-11-17** | Codex | main.tex/pdf, slides, entornoRTOS/src/include/tests/resultados y documentación; matriz CSV/XLSX/RIS, docs/rtos, docs/mejora, plan, rúbrica, narración y contratos | Cerradas mejoras locales I06–I19 e I22–I34; I21 alternativa histórica. Conservados enfoque, RQ y datos base. | Pruebas completas y ZIP limpio PASS; 9 CSV y 8 derivados reproducidos; texto de ambos PDF idéntico; 10 páginas solo texto; 10 DOI alineados. I20 institucional e I35 humana pendientes. |
| **2026-11-17** | Codex | main.tex/main.pdf, docs/mejora/, plan, entornoRTOS/tests/resumen_sensibilidad.py, resultados/resumen_sensibilidad.csv, Makefile y README del entorno, contratos | Ejecutadas I01–I05 conservando enfoque y datos originales. | 48 hashes; conteo y control negativo PASS; CSV intactos; compilación sin indefinidas ni overfull, 8.321 palabras. |
| **2026-11-17** | Codex | `docs/PLAN_MEJORA_ITERATIVO_2026-11-17.md`, `AGENTS.md` | Plan de mejora conservando enfoque, tesis y RQ: I00 verificada y 35 iteraciones pendientes con entradas, salidas y controles; añade dependencias reales de corpus, horizonte y capacidad de trazas. | Procesados CSV, tres matrices XLSX y cuatro trazas; 52 configuraciones únicas por modo confirmadas; coincidencias DOI 7/10 matrices y 5/10 exportación inicial; IDs I00–I35 completos y sin duplicados. Sin cambios en artículo ni experimentos. |
| **2026-11-17** | Codex | `docs/AUDITORIA_JURADO_2026-11-17.md`, `AGENTS.md` | Auditoría científica, editorial y de reproducibilidad solicitada; error de conteo detectado (61 corridas, 52 configuraciones únicas por modo); artículo y experimentos sin modificar. | ZIP extraído con unzip en /tmp; make clean evidence PASS; cinco CSV y siete archivos gráficos idénticos; PDF recompilado con texto idéntico; 9 páginas sin carátula/flotantes/bibliografía; 22 claves resueltas. |
| **2026-11-16** | Codex | main.tex, main.pdf, references.bib, entornoRTOS/, docs/rtos/, docs/REVISION_RUBRICA.md, docs/reproduccion_rtos.zip, fuentes/, slides/, simulacion3D/NARRACION.md, contratos AGENTS.md | Reescritura y ampliación del informe, rediseño acotado del experimento, corpus 2022–2025 y alineación de exposición. | GCC y Clang: pruebas y trazas correctas; UBSan y diez mutaciones verificados; 60 trabajos base, 28 corridas de carga y 122 de sensibilidad; PDF de 12 páginas; ZIP de diez PDF. |
| **2026-11-15** | OpenCode (DeepSeek V4.1 Flash) | `main.tex`, `references.bib`, `main.pdf`, `AGENTS.md`, `Matriz_Fuentes_15.xlsx`, `slides/presentacion.tex`, `slides/presentacion.pdf`, `docs/REVISION_RUBRICA.md` | Ejecuta I1–I16 del plan docente: título con patrón “Sistemas de tiempo real (RTOS): análisis técnico de…”, resumen de 219 palabras sin citas, 6 keywords específicas, estrategia de revisión, tabla del corpus, discusión por hipótesis H1–H3, DOI visibles, hoja `09_Sistematizacion`, diapositivas y checklist de coevaluación. | `./build.sh` OK: 10 páginas; 6.700 palabras; 0 overfull; 0 indefinidas; 14 DOI en `main.bbl`; Excel: 15 fuentes, 17 columnas, 0 campos clave vacíos; slides: 13 páginas, 0 errores. |
| **2026-11-09** | OpenCode (Claude Haiku 5.5) | `main.tex`, `references.bib`, `AGENTS.md`, `main.pdf`; `entornoRTOS/tests/barrido_med3.sh`, `entornoRTOS/tests/analisis_bloqueo.py`, `entornoRTOS/resultados/barrido_med3.csv`, `entornoRTOS/resultados/analitico_med3.csv`, `entornoRTOS/resultados/README.md`, `entornoRTOS/AGENTS.md` | Redacción completa del artículo según el plan aprobado (IMRyD). Se añade el cálculo analítico del bloqueo de `bc_dist` (recurrencia de tiempo de respuesta), el barrido versionado (11 valores) y la predicción del umbral 79–80 ms, verificada en copia temporal. Se corrigen atribuciones a Reeves, UNWIND, censura del bloqueo y fin de sección crítica; se incorporan Durkin, Prause, Brau y Joseph & Pandya. Se verifican por DOI Liu, Sha y Prause. | `./build.sh` OK: 8 páginas; 0 *overfull*; 0 referencias indefinidas; texcount 4.949 palabras de texto; `make test` PASS; `validate_traces.py` PASS; barrido de 9 puntos previos idéntico; 79 ms: 0 reinicios; 80 ms: 3 reinicios; `config.h` sin cambios. |
| **2026-11-07** | OpenCode (DeepSeek V4.1 Flash) | `fuentes/analisis_bibliografico/Matriz_Fuentes_15.xlsx`, `AGENTS.md` | Crea la matriz de 15 fuentes (10 RTOS + 4 Pathfinder + 1 nota interna) con 10 hojas y extracción de resumen, marco teórico, método, resultados, discusión y conclusiones. | Validación 45/45 PASS: 15 fuentes, 10 RTOS, 5 Pathfinder, 16 filas de archivo (15 reales + 1 ausente), 10 hojas; `zipfile.testzip()` y `load_workbook()` OK. |
| **2026-11-07** | OpenCode (DeepSeek V4.1 Flash) | `main.tex` (restaurado) | Restaura la fuente del artículo desde `HEAD`; no se restaura el `.docx`. | `git restore main.tex`; 420 líneas; `git status` mantiene el `.docx` borrado y las fuentes nuevas sin trackear. |
| **2026-11-07** | Codex | `AGENTS.md`; detectado `fuentes/P4-mars.pdf` (sin modificar) | Ampliada la búsqueda de fuentes explicativas no Scopus; añadidos el informe de Pathan y el capítulo de modelado de la tesis de Brau con límites de uso. Durante la verificación se encontró local el PDF de Durkin; Codex no lo descargó y no se determinó su procedencia. | Leídos el apartado técnico del informe y §VII.2 (pp. 132–140) de la tesis; comparados mecanismo de bloqueo y arreglo con Reeves (1999); `P4-mars.pdf`: 3 páginas. |
| **2026-11-07** | Codex | `AGENTS.md` | Búsqueda comparativa de fuentes adicionales centradas en Pathfinder; registradas como candidatas Durkin (1998) y Prause et al. (2024), con diferencias de nivel de detalle y una discrepancia sobre pérdida de datos. Sin descargas ni cambios al corpus local. | Artículo de Durkin leído en sus 3 páginas; revisión de Prause verificada en registro institucional y contrastada con la cuenta de Reeves; JPL confirma que el lander retransmitía comunicaciones del rover. |
| **2026-11-05** | OpenCode (DeepSeek V4.1 Flash) | `.gitignore`, `AGENTS.md`; `entornoRTOS/`, `simulacion3D/` (retirados del índice) | Excluye los entornos locales de Git/GitHub y los retira del índice sin borrar archivos. | `git ls-files` ya no los lista; archivos intactos en disco. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `entornoRTOS/` (fuentes, tests, trazas, viewer) | Congela la base empírica del artículo: S0–S3, pruebas de bus y contexto, determinismo y trazas versionadas. Commit `6041471`. | `make test` PASS: S0 0/17, S1 3/125, S2 0/5, S3 0/3; determinismo PASS. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `main.tex`, `references.bib`, `AGENTS.md` | Reapertura del artículo; 16 referencias verificadas; borrador completo con Introducción, marco teórico, Método, Resultados S0–S3, timeline, discusión y conclusiones. | `./build.sh` OK; 8 páginas; 5.221 palabras; 0 overfull; 16 citas sin undefined. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `simulacion3D/build_scene.py`, `modules/`, `blender/pathfinder_failure.blend`, `out/frames/film/`, `out/pathfinder_failure.mp4`, `README.md`, `simulacion3D/AGENTS.md`, `AGENTS.md` | I3–I9 del film: escena completa de 15 planos, animación, render 1080p de 4320 frames, codificación con fades y verificación. | Render 59:42 (0,85 s/frame); `ffprobe`: 1920 × 1080, 24 fps, 180,0 s, H.264, yuv420p, sin audio, 32.256.132 bytes; `ffmpeg -f null` DECODE_OK. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `simulacion3D/animatic.py`, `blender/animatic.blend`, `out/animatic.mp4`, `README.md`, `simulacion3D/AGENTS.md`, `AGENTS.md` | I2 del film: animatic de 18 s con terreno, lander, rover, ciudad y cerrojo; render 720p y MP4 de revisión. | `ffprobe`: 1280 × 720, 24 fps, 18,0 s, H.264, sin audio; ~5 min de render. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `simulacion3D/STORYBOARD.md`, `NARRACION.md`, `README.md`, `simulacion3D/AGENTS.md`, `AGENTS.md` | I1 del film: storyboard derivado de §4 con 15 planos y frames exactos; narración en vivo de 387 palabras con mapa de bloques y límites de honestidad. | 15 planos suman 180 s / 4320 frames; guion 387 palabras (~2:46 a 140 ppm, con pausas ~2:55); revisión de límites. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `simulacion3D/README.md`, `build_scene.py`, `render.sh`, `modules/`, `assets/code/`, `assets/fonts/`, `blender/pathfinder_failure.blend`, `out/spike/`, `simulacion3D/.gitignore`, `simulacion3D/AGENTS.md`, `AGENTS.md` | I0 del film: escena base EEVEE, texturas reales de código/terminal desde `entornoRTOS/`, medición de render y corrección de los nombres de salida. | 1080p 7,64 s en frío / 3,35 s con caché; 720p 1,24 s; `make_textures.py` OK; `py_compile` OK. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `entornoRTOS/`, `simulacion3D/AGENTS.md`, `AGENTS.md` | Implementado el entorno RTOS determinista en C11 + ensamblador (`src/switch.S`), mutex con/sin PIP, `select()`, software de vuelo y pruebas S0–S3; `make test` PASS; actualizadas las referencias `../demo/` → `../entornoRTOS/`. | `make test`: S0 0, S1 3, S2 0, S3 0; trazas deterministas; `run-pip-off` RESET; `run-pip-on` OK. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `simulacion3D/AGENTS.md`, `AGENTS.md` | Ampliado el contrato local con la secuencia completa del film (15 planos detallados), guion técnico, dirección de arte, pipeline, integración del demo C y criterios de aceptación. | `wc -l` = 803; 15 planos; tablas y secciones revisadas; `AGENTS.md` global sincronizado. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `simulacion3D/AGENTS.md`, `AGENTS.md` | Creación del contrato local del film 3D y registro del cambio de alcance a "solo film" (artículo y motor S0–S5 archivados; riesgo académico asumido). | `ls -la simulacion3D`; contrato revisado; §3, §6, §7, §8.1, §8.2 y §8.4 actualizados. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `AGENTS.md` | Añadido §4.6 *Mapa de explotación del corpus*: escala 1–5, tabla maestra de 16 fuentes, fichas detalladas con anclas de página, matriz de cobertura por sección, huecos y regla de uso. | Anclas verificadas con `pdftotext` y `pdfinfo`; 16 fichas; matriz de cobertura; `./build.sh` sin cambios. |
| **2026-11-02** | OpenCode (DeepSeek V4.1 Flash) | `AGENTS.md`, `docs/HISTORIAL.md`, `.gitignore`, `.git/`; eliminado `fuentes/analisis_bibliografico/Untitled Document` | Reestructuración de `AGENTS.md` en §0–§9: regla R0, definición del proyecto, corpus verificado, diseño del artículo, diseño de la simulación, inventario y protocolo. Historial anterior movido a `docs/HISTORIAL.md`. Repositorio Git inicializado (commit `b416dbd`) y eliminado archivo basura de 1 byte. | `AGENTS.md` con 9 secciones y referencias internas coherentes; `docs/HISTORIAL.md` con la tabla histórica; `./build.sh` sin errores; `main.pdf` = 2 páginas; `texcount` = 0 palabras de cuerpo. |
| **2026-10-31** | Codex | `fuentes/` | Descarga y lectura de las dos cuentas de Glenn E. Reeves (1997 y 1999); separadas del corpus Q1/Q2 por ser anteriores a 2020. | Fuentes locales verificadas. |
| **2026-10-31** | Codex | `fuentes/analisis_bibliografico/` | Cierre de trazabilidad: EID de Manjunath y Guasque; actualización de matriz; VOSviewer y RIS preparados. | 8/10 en CSV; 2 EID externos. |
| **2026-10-31** | Codex | `fuentes/`, `fuentes/analisis_bibliografico/` | Recopilación de 10 PDFs 2020–2025, matriz, ZIP, RIS/BibTeX y datos VOSviewer. | ZIP con 10 artículos; PDFs completos. |
| **2026-10-30** | OpenCode (DeepSeek V4.1 Flash) | Todo el repositorio | Reset integral del desarrollo FreeRTOS/IoT; esqueleto IEEE y `AGENTS.md` al estado de reinicio. | `main.pdf` = 2 páginas; 0 errores. |

> El historial anterior al 2026-10-30 está en `docs/HISTORIAL.md`.

### 8.4. Inventario de archivos

**Cierre vigente 17/11/2026:** `docs/mejora/CIERRE_2026-11-17.md`, `EVIDENCIA_DOCUMENTAL.md`, `REPRODUCCION.md`, `entorno_verificado.json`, `extension_texto.txt`, `manifest_paquete.json`; scripts de conciliación, matriz, empaquetado y verificación; registros `verificacion_*.log` y `compilacion_*.log`. Nuevos `Matriz_revision_10_RTOS.csv/.xlsx`, su archivo auxiliar de inspección `.xlsx.inspect.ndjson` y `Mendeley_revision_10_RTOS.ris` en análisis bibliográfico. Nuevos `entornoRTOS/tests/robustez.py`, tres `resultados/robustez_*.csv`, `docs/rtos/frontera.tex` y `literatura.tex`. Actualizados C/configuración/extractor/generador/Makefile y README del entorno, artículo y PDF, slides y PDF, narración, plan, rúbrica, README del corpus y tres contratos AGENTS. `docs/reproduccion_rtos.zip`: 66 entradas, 65 hashes, probado. Los PDF fuente permanecen en raíz de fuentes y el ZIP de diez artículos conserva su contenido original. No se modificó el MP4 ni se recuperó el DOCX ausente.

**Ejecución 17/11:** nuevos `docs/mejora/base_2026-11-17.json`, `docs/mejora/METRICAS_Y_PARAMETROS.md`, `entornoRTOS/tests/resumen_sensibilidad.py`, `entornoRTOS/resultados/resumen_sensibilidad.csv`; actualizados main.tex/main.pdf, Makefile del entorno, README del entorno/resultados, plan y contratos.

**Adición del plan (2026-11-17):** `docs/PLAN_MEJORA_ITERATIVO_2026-11-17.md`, plan operativo de mejora, 35 iteraciones de implementación pendientes y una revisión inicial completada; incluye mapa del artículo, datos revisados, comprobaciones y criterios de aceptación.

**Adición 2026-11-17:** `docs/AUDITORIA_JURADO_2026-11-17.md`, auditoría completa por sección, hallazgos H1–H8, comprobaciones y preguntas de defensa. Los archivos temporales de reproducción están fuera del repositorio. El estado vigente de main.tex/main.pdf es 12 páginas y 8.292 palabras; references.bib contiene 22 entradas. Las filas fechadas anteriores se conservan como inventario histórico.

Edición vigente: main.tex/main.pdf (informe de revisión, 12 páginas), references.bib (22 entradas), docs/rtos/ (tablas y figuras), docs/reproduccion_rtos.zip (fuente, pruebas, datos y LaTeX), docs/REVISION_RUBRICA.md (revisión, guion y ensayo), fuentes/analisis_bibliografico/{corpus_revision.csv,RTOS_10_articulos_2022-2025.zip}, tres PDF de acceso abierto en fuentes/ y README_corpus_RTOS.md actualizado, slides/presentacion.{tex,pdf}, entornoRTOS/ (código y evidencia detallados en su contrato local), y simulacion3D/NARRACION.md (guion actualizado). El inventario histórico siguiente conserva el estado de incorporaciones anteriores.

> **Nota 2026-11-05:** `entornoRTOS/` y `simulacion3D/` se conservan en disco pero están **excluidos de Git/GitHub** por tamaño. Las filas de esos directorios describen archivos locales, no versionados.

| Ruta | Tipo | Propósito | Estado | Última modificación |
| :--- | :--- | :--- | :--- | :--- |
| `AGENTS.md` | Documento maestro | Reglas, definición, estado y mapa de fuentes | Activo; incluye §4.6 y fuentes secundarias candidatas | 2026-11-24 · Carlos / Antigravity |
| `docs/caratula_lasalle.tex` | LaTeX | Respaldo de carátula institucional La Salle | Retirada de `main.tex`; conservada como respaldo | 2026-11-24 · Carlos / Antigravity |
| `docs/HISTORIAL.md` | Archivo | Bitácora anterior | Activo | 2026-11-02 · OpenCode |
| `main.tex` | LaTeX | Artículo IEEE directo (sin carátula ni subtítulos) | Artículo completo (11 páginas, 7.983 palabras) | 2026-11-24 · Carlos / Antigravity |
| `main.pdf` | PDF generado | Compilación del artículo | 11 páginas; 7.983 palabras | 2026-11-24 · Carlos / Antigravity |
| `docs/rtos/literatura.tex` | LaTeX | Tabla I de artículos recientes 2022–2025 | Vocabulario simplificado; 10 entradas | 2026-11-24 · Carlos / Antigravity |
| `references.bib` | BibTeX | Citas | 20 entradas; 14 DOI visibles | 2026-11-15 · OpenCode |
| `IEEEtran.cls` / `.bst` | Clase/estilo | Formato IEEE | Estable | 2026-10-11 |
| `build.sh` / `Makefile` | Scripts | Compilación y conteo | Estable | 2026-10-30 |
| `img/logoLaSalleUniversidad.png` | Imagen | Logo de carátula | Estable | 2026-10-11 |
| `fuentes/*.pdf` | Corpus | 10 papers + copia ReTiF + Durkin + Pathan | Completo | 2026-11-07 |
| `fuentes/P4-mars.pdf` | PDF secundario | Durkin (1998), artículo de revista sobre Pathfinder, 3 páginas | Presente en disco; procedencia de incorporación no identificada | 2026-11-07 |
| `fuentes/Report_MarsPathFinder.pdf` | PDF secundario | Pathan, informe de seminario sobre el caso, 14 páginas | Presente en disco; fuente secundaria, no arbitrada | 2026-11-07 |
| `fuentes/*.html` | Fuentes primarias | Reeves 1997/1999 | Completo | 2026-10-31 |
| `fuentes/Mars_Pathfinder_reinicios_1997.docx` | Notas | Síntesis interna (no citable) | **Ausente en disco** (2026-11-07); no incluida en el conteo real | 2026-10-31 |
| `fuentes/analisis_bibliografico/Matriz_Bibliografica_RTOS.xlsx` | Datos | Matriz bibliográfica | Completo | 2026-10-31 |
| `fuentes/analisis_bibliografico/Fuentes_Nivel_Academico.xlsx` | Hoja de cálculo | Fuentes y criterios de nivel académico | Revisado; base de la matriz | 2026-11-07 |
| `fuentes/analisis_bibliografico/Matriz_Fuentes_15.xlsx` | Hoja de cálculo | Matriz de 15 fuentes y extracción; incluye `09_Sistematizacion` (15 fuentes, 17 columnas) | Completo; 45/45 PASS; 0 vacíos clave | 2026-11-15 · OpenCode |
| `fuentes/analisis_bibliografico/Matriz_Fuentes_15_*.csv` | Datos | Exportación de control de las hojas 02, 04, 05 y 07 | Completo | 2026-11-07 · OpenCode |
| `fuentes/analisis_bibliografico/Matriz_Rtos_10.csv` | Datos | Matriz en abierto | Completo | 2026-10-31 |
| `fuentes/analisis_bibliografico/scopus_10_original.csv` | Datos | Exportación Scopus (8/10) | Parcial | 2026-10-31 |
| `fuentes/analisis_bibliografico/RTOS_10_articulos_2020-2025.zip` | ZIP | Corpus final | Completo | 2026-10-31 |
| `fuentes/analisis_bibliografico/Referencias_Rtos.bib` | BibTeX | Borrador de citas | Parcial | 2026-10-31 |
| `fuentes/analisis_bibliografico/Referencias_Mendeley.ris` | RIS | Importación Mendeley | Completo | 2026-10-31 |
| `fuentes/analisis_bibliografico/VOSviewer_*` | Datos | Mapa bibliométrico | **Inconsistente** | 2026-10-31 |
| `sim/` | Código | Motor S0–S5 | **Archivado** (sustituido por el film) | — |
| `entornoRTOS/` | Código | Entorno RTOS modelo + software de vuelo; S0–S3 | **Local; fuera de Git** (2026-11-05); base empírica (commit `6041471`) | 2026-11-02 · OpenCode |
| `entornoRTOS/AGENTS.md` | Documento | Contrato local del entorno RTOS | Activo | 2026-11-09 · OpenCode |
| `entornoRTOS/tests/barrido_med3.sh` | Shell | Regenera el barrido de `med_3` en copia temporal | Activo | 2026-11-09 · OpenCode |
| `entornoRTOS/tests/analisis_bloqueo.py` | Python | Cálculo analítico del bloqueo de `bc_dist` | Activo | 2026-11-09 · OpenCode |
| `entornoRTOS/resultados/analitico_med3.csv` | Datos | Predicción analítica frente al barrido | Activo | 2026-11-09 · OpenCode |
| `simulacion3D/AGENTS.md` | Documento | Contrato local completo: secuencia de 15 planos, producción, pipeline y R0 | Activo; cierre registrado | 2026-11-02 · OpenCode |
| `simulacion3D/README.md` | Documento | Build, render y entregable final | Activo | 2026-11-02 · OpenCode |
| `simulacion3D/STORYBOARD.md` | Documento | Guion visual de 15 planos, 4320 frames | Activo (I1) | 2026-11-02 · OpenCode |
| `simulacion3D/NARRACION.md` | Documento | Guion en vivo de 387 palabras | Activo (I1) | 2026-11-02 · OpenCode |
| `simulacion3D/build_scene.py` | Python | Escena completa de 15 planos | Activo | 2026-11-02 · OpenCode |
| `simulacion3D/animatic.py` | Python | Animatic de 18 s | Activo | 2026-11-02 · OpenCode |
| `simulacion3D/render.sh` | Script | Envoltorio de build, test y render por plano | Activo | 2026-11-02 · OpenCode |
| `simulacion3D/modules/` | Python | `terrain`, `lander`, `rover`, `tasks`, `cameras`, `materials`, `render` | Completo | 2026-11-02 · OpenCode |
| `simulacion3D/blender/pathfinder_failure.blend` | Blender | Proyecto editable (escena completa) | Activo | 2026-11-02 · OpenCode |
| `simulacion3D/blender/animatic.blend` | Blender | Proyecto del animatic | Activo | 2026-11-02 · OpenCode |
| `simulacion3D/out/animatic.mp4` | Video | Animatic de revisión, 18 s | Activo | 2026-11-02 · OpenCode |
| `simulacion3D/out/frames/film/` | PNG | Render final de 4320 frames | Completo | 2026-11-02 · OpenCode |
| `simulacion3D/out/pathfinder_failure.mp4` | Video | Entregable final 1080p, 24 fps, 3:00, sin audio | Completo | 2026-11-02 · OpenCode |
| `simulacion3D/assets/code/` | Imágenes/Script | Texturas reales de código/terminal y generador | Activo | 2026-11-02 · OpenCode |
| `simulacion3D/assets/fonts/` | Fuentes | DejaVu Sans Mono | Activo | 2026-11-02 · OpenCode |
| `simulacion3D/out/spike/` | PNG | Frames de prueba (ignorados por git) | Activo | 2026-11-02 · OpenCode |
| `slides/` | Presentación | Diapositivas de la exposición | Completo (13 páginas) | 2026-11-15 · OpenCode |
| `slides/presentacion.tex` | LaTeX/Beamer | Fuente de las diapositivas | Activo | 2026-11-15 · OpenCode |
| `slides/presentacion.pdf` | PDF | Diapositivas de la exposición | Completo (13 páginas) | 2026-11-15 · OpenCode |
| `docs/REVISION_RUBRICA.md` | Documento | Checklist de coevaluación y revisión técnica | Activo | 2026-11-15 · OpenCode |
| `.gitignore` | Git | Exclusiones | Activo | 2026-11-02 · OpenCode |

---

## 9. Protocolo de actualización para futuros agentes

### 9.1. Antes de responder

1. Leer `AGENTS.md` completo, en especial §8.1 (estado) y §3 (definición).
2. Revisar el inventario §8.4 para no pisar trabajo existente.
3. Si hay conflicto entre el documento y el disco, corregir el documento.

### 9.2. Durante la ejecución

1. Respetar la tesis, las RQ y el presupuesto de §3 y §6.
2. No introducir afirmaciones sin fuente; distinguir primaria/secundaria.
3. No cambiar el alcance sin actualizar §3 y §6.
4. Mantener la simulación determinista y reproducible.

### 9.3. Al cerrar el turno (R0)

- [ ] ¿Creé, modifiqué, moví o eliminé archivos?
- [ ] ¿Añadí la fila en §8.3 con archivos y verificación?
- [ ] ¿Actualicé §8.4?
- [ ] ¿Actualicé §8.1 y §8.2?
- [ ] ¿Actualicé §3, §6 o §7 si cambió el alcance?
- [ ] ¿Compilé o verifiqué lo que corresponda?
- [ ] ¿Otro agente puede reproducir el turno con lo que quedó escrito?

### 9.4. Plantilla de entrada de bitácora

```markdown
| **AAAA-MM-DD** | Agente (modelo) | `ruta1`, `ruta2` | Qué se hizo y por qué | Cómo se verificó |
```

### 9.5. Plantilla de fila de inventario

```markdown
| `ruta` | Tipo | Propósito | Estado | AAAA-MM-DD · Agente |
```

---

*Fin del documento. Si estás leyendo esto y vas a modificar un archivo, la última sección que debes editar es §8.*
