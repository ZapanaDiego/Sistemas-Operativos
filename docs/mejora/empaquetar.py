#!/usr/bin/env python3
"""Paquete explícito de fuentes y datos vigentes; conserva permisos de ejecución."""
from pathlib import Path
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[2]
files=[ROOT/p for p in ['main.tex','main.pdf','references.bib','IEEEtran.cls','IEEEtran.bst','build.sh','Makefile','img/logoLaSalleUniversidad.png','slides/presentacion.tex','slides/presentacion.pdf','entornoRTOS/Makefile','entornoRTOS/README.md','entornoRTOS/resultados/README.md','entornoRTOS/viewer/viewer.html','docs/mejora/REPRODUCCION.md','docs/mejora/METRICAS_Y_PARAMETROS.md','docs/mejora/EVIDENCIA_DOCUMENTAL.md']]
for directory,suffixes in [('entornoRTOS/src',{'.c','.S'}),('entornoRTOS/include',{'.h'}),('entornoRTOS/tests',{'.py','.sh','.c'}),('docs/rtos',{'.csv','.tex'})]:
 files += [p for p in (ROOT/directory).iterdir() if p.is_file() and p.suffix in suffixes]
files += [ROOT/'entornoRTOS/resultados'/f'{n}.csv' for n in ['trabajos','escenarios','barrido_v2','sensibilidad','limite_plazo','resumen_sensibilidad','robustez_horizonte','robustez_sensibilidad','robustez_paso']]
files=sorted(set(files))
manifest=[{'archivo':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in files]
mp=ROOT/'docs/mejora/manifest_paquete.json';mp.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
with zipfile.ZipFile(ROOT/'docs/reproduccion_rtos.zip','w',zipfile.ZIP_DEFLATED) as z:
 for p in files+[mp]:z.write(p,p.relative_to(ROOT))
print('Paquete:',len(files)+1,'archivos; manifiesto SHA-256:',len(manifest))
