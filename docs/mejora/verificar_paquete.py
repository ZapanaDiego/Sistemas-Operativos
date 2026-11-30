#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,subprocess,tempfile
ROOT=Path(__file__).resolve().parents[2]
with tempfile.TemporaryDirectory(prefix='revision_rtos_') as tmp:
 p=Path(tmp)
 subprocess.run(['unzip','-q',str(ROOT/'docs/reproduccion_rtos.zip'),'-d',tmp],check=True)
 manifest=json.loads((p/'docs/mejora/manifest_paquete.json').read_text())
 for r in manifest:assert hashlib.sha256((p/r['archivo']).read_bytes()).hexdigest()==r['sha256'],r['archivo']
 print('PASS: integridad',len(manifest),'archivos',flush=True)
 subprocess.run(['make','-C',str(p/'entornoRTOS'),'clean','robustez'],check=True)
 generated=[r for r in manifest if r['archivo'].startswith(('entornoRTOS/resultados/','docs/rtos/')) and r['archivo'].endswith(('.csv','.tex'))]
 for r in generated:assert (p/r['archivo']).read_bytes()==(ROOT/r['archivo']).read_bytes(),r['archivo']
 print('PASS: datos y tablas idénticos',len(generated),flush=True)
 subprocess.run(['bash','build.sh'],cwd=p,check=True)
 for _ in range(2):subprocess.run(['pdflatex','-interaction=batchmode','-halt-on-error','-output-directory','slides','slides/presentacion.tex'],cwd=p,check=True,stdout=subprocess.DEVNULL)
 for pdf in ['main.pdf','slides/presentacion.pdf']:
  a=subprocess.check_output(['pdftotext',str(p/pdf),'-']);b=subprocess.check_output(['pdftotext',str(ROOT/pdf),'-']);assert a==b,pdf
  print('PASS: texto PDF idéntico',pdf,flush=True)
 print('PASS: paquete final reproducido en extracción limpia',flush=True)
