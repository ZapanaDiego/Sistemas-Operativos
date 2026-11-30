#!/usr/bin/env python3
"""Exportación documental local; no es una descarga ni exportación Scopus."""
import csv, json, re, hashlib, zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'fuentes/analisis_bibliografico'
manifest=list(csv.DictReader((OUT/'corpus_revision.csv').open()))
old=list(csv.DictReader((OUT/'Matriz_Fuentes_15_RTOS.csv').open(encoding='utf-8-sig'),delimiter=';'))
bydoi={r['DOI'].lower():r for r in old}
# Parse balanced braced fields, preserving nested BibTeX accents.
entries={}
for part in re.split(r'(?m)^@', (ROOT/'references.bib').read_text())[1:]:
 key=part.split('{',1)[1].split(',',1)[0]; fields={}
 for m in re.finditer(r'(\w+)\s*=\s*\{',part):
  start=m.end();level=1;i=start
  while level:
   if part[i]=='{' and part[i-1]!='\\':level+=1
   elif part[i]=='}' and part[i-1]!='\\':level-=1
   i+=1
  fields[m[1]]=part[start:i-1]
 entries[key]=fields
bibdoi={v.get('doi','').lower():(k,v) for k,v in entries.items() if v.get('doi')}
# Facts verified in the local PDFs, abstract + passages noted in Ancla.
facts={
'akesson2022survey':('Países Bajos; Alemania; Reino Unido','Encuesta','Respuestas de 120 profesionales; cuestionario y análisis por dominio','Caracterizar la práctica industrial de sistemas de tiempo real','Encuesta a profesionales y contraste con conocimientos de la comunidad','Describe uso de RTOS y políticas de planificación en la muestra','Muestra no probabilística; no mide prevalencia mundial','PDF 1 y 10–14, 20–21; autores en PDF 1'),
'guasque2022schedulability':('España','Análisis y evaluación','Modelo de tareas multicore con contención; evaluación de asignadores','Acotar interferencia de recursos compartidos con prioridades dinámicas','Dos cotas basadas en demanda para plazos restringidos','Dos cotas de planificabilidad con distinto costo y pesimismo','Prioridades dinámicas y multicore; no equivale al mutex uniprocesador','PDF 1, 5–21; afiliación en PDF 1'),
'lee2022assignment':('Luxemburgo; Canadá','Optimización y evaluación','Seis sistemas industriales y sistemas sintéticos','Asignar prioridades con margen al plazo y restricciones de ingeniería','Coevolución multiobjetivo OPAM; comparación con búsqueda aleatoria, secuencial y asignación profesional','Mejora los resultados frente a los comparadores dentro de los casos evaluados','Análisis offline con soluciones aproximadas; no implementa la corrección PIP de Pathfinder','PDF 1 y sección de evaluación; afiliaciones PDF 49'),
'salman2022multiprocessor':('Suecia','Modelo y evaluación','Tareas elásticas bajo reservas MPS en multiprocesadores','Planificar aplicaciones con requisitos temporales ajustables','Comparación de algoritmos EDF dentro de reservas de suministro mínimo paralelo','Planificabilidad comparable a algoritmos sobre procesadores dedicados en la evaluación','Tareas elásticas y reservas; no es una reparación del mutex de vuelo','PDF 1–7; afiliación en PDF 1'),
'farina2023enabling':('Italia; Alemania','Experimento hardware','Mediciones de contención de memoria en Intel con RDT y MBA','Aislar accesos a memoria de núcleos críticos','Detección de interferencia y regulación mediante capacidades de Intel','La ocupación de cola permite estimar interferencia; evalúa regulación de ancho de banda','Interferencia de memoria multicore, distinta del bloqueo por mutex','PDF 1 y 3–12; afiliaciones PDF 1'),
'he2024resource':('China (incluido Hong Kong); Corea del Sur','Análisis y evaluación','Modelos de tareas paralelas; experimentos de recuperación de recursos','Recuperar capacidad para tareas blandas o ahorro energético conservando plazos duros','Asignación escalonada; pruebas de planificabilidad y evaluación de recursos','Recupera más recursos que los enfoques comparados bajo sus hipótesis','Garantías condicionadas al modelo de tareas paralelas; no reproduce Pathfinder','PDF 1 y 28–32; afiliaciones PDF 37'),
'manjunath2024framework':('Austria','Verificación estática','Código de cambio de contexto AUTOSAR y arranque FreeRTOS en AURIX TriCore; dataset DOI 10.6084/m9.figshare.25657482','Verificar código RTOS de bajo nivel frente a efectos hardware','Resultados de análisis WCET con OTAWA como entrada a verificación','Demuestra análisis de sincronización y riesgos de pipeline en dos secuencias de RTOS','Dependencia del modelo hardware; no verifica todo VxWorks ni el vuelo','PDF 1 y 3–10; afiliaciones PDF 1'),
'prause2024fatal':('Alemania','Revisión documental','Relatos y publicaciones sobre más de dos docenas de incidentes espaciales','Reunir lecciones de fallos de software espacial','Revisión narrativa de casos históricos; Pathfinder en sección 3.12','Relaciona errores de software y pérdidas operacionales en distintos casos','Fuente secundaria; afirmación de ciencia ya recogida perdida contradice Reeves; no usarla como evidencia primaria','PDF 1; sección 3.12 (Pathfinder)'),
'silva2024chameliot':('Portugal; Tailandia','Prototipo hardware','RISC-V/FPGA; RIOT, Zephyr y FreeRTOS; microbenchmarks API y Thread Metric','Acelerar servicios de sistemas operativos IoT','Acelerador con acoplamiento estrecho o laxo; ensayos de latencia, rendimiento y recursos','Implementa propietario y prioridades de espera del mutex; actualiza cola lista ante herencia','Resultados de FPGA/IoT; no transfieren tiempos al VxWorks de Pathfinder','pp. 169–170 / PDF 20–21; resumen PDF 1; afiliaciones PDF 47'),
'deoliveira2025timerlat':('Italia','Herramienta y medición','Trazas Linux con diferentes cargas y configuraciones','Medir y diagnosticar latencias de planificación','Descomposición de IRQ, hilo y usuario con trazas y análisis automático','Permite atribuir componentes de la latencia y comparar configuraciones','Linux/PREEMPT_RT; máximos observados no son cotas universales de WCET','PDF 1, 9–11; versión de autor con cabecera de plantilla'),
}
rows=[];ris=[]
for i,r in enumerate(manifest,1):
 key,b=bibdoi[r['doi'].lower()];f=facts[key]
 o=bydoi.get(r['doi'].lower(),{})
 row={'ID':f'R{i:02d}','Clave BibTeX':key,'Título':o.get('Título',b['title'].replace('{','').replace('}','')),'Autores':o.get('Autores',b['author'].replace(' and ','; ')),'Año edición':int(r['anio_edicion']),'Revista':b['journal'],'DOI':r['doi'],'País de afiliación':f[0],'Tipo de evidencia':f[1],'Datos / procedencia':f[2],'Objetivo':f[3],'Método':f[4],'Resultado utilizado':f[5],'Límite':f[6],'Ancla':f[7],'Uso en investigación':r['uso'],'PDF':r['archivo'],'Cuartil': 'Pendiente verificar revista, año y categoría; no atribuido al artículo','Verificación':'2026-11-17: PDF local, metadatos y pasajes indicados; no nueva exportación Scopus'}
 rows.append(row)
 assert (ROOT/'fuentes'/r['archivo']).read_bytes().startswith(b'%PDF')
 tags=['TY  - JOUR','ID  - '+key,'TI  - '+row['Título']]
 tags+=['AU  - '+a.strip() for a in row['Autores'].split(';')]
 for tag,k in [('PY','year'),('JO','journal'),('VL','volume'),('IS','number')]:
  if b.get(k): tags.append(tag+'  - '+b[k])
 pages=b.get('pages','').split('--')
 if pages[0]:tags.append('SP  - '+pages[0])
 if len(pages)>1:tags.append('EP  - '+pages[1])
 tags+=['DO  - '+r['doi'],'UR  - https://doi.org/'+r['doi'],'N1  - PDF local: '+r['archivo'],'ER  - ','']
 ris+=tags
with (OUT/'Matriz_revision_10_RTOS.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0],delimiter=';');w.writeheader();w.writerows(rows)
(OUT/'Mendeley_revision_10_RTOS.ris').write_text('\n'.join(ris),encoding='utf-8')
# Preserve antecedents separately in the workbook; old master remains unchanged.
ante=[r for r in old if r['DOI'].lower() not in {x['doi'].lower() for x in manifest}]
(ROOT/'docs/mejora/corpus_para_matriz.json').write_text(json.dumps({'revision':rows,'antecedentes':ante},ensure_ascii=False,indent=2))
with zipfile.ZipFile(OUT/'RTOS_10_articulos_2022-2025.zip') as z:
 assert set(z.namelist())==set(r['archivo'] for r in manifest)
 for r in manifest:assert z.read(r['archivo'])==(ROOT/'fuentes'/r['archivo']).read_bytes()
assert len(rows)==len(set(r['DOI'].lower() for r in rows))==10
print('PASS: 10 DOI únicos; PDFs, matriz, RIS, referencias y ZIP coinciden. Antecedentes conservados:',len(ante))
