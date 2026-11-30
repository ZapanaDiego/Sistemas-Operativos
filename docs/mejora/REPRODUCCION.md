# Reproducción de la revisión RTOS — 17/11/2026

El ZIP `docs/reproduccion_rtos.zip` incluye fuente C11/x86-64, pruebas, nueve CSV vigentes (cinco base, resumen de sensibilidad y tres de robustez), generadores, tablas, artículo, referencias, presentación y esta guía. No requiere Scopus ni los PDF bibliográficos para regenerar el experimento. Los diez artículos permanecen en su ZIP independiente y en la raíz de fuentes.

En Linux x86-64, con GCC (o Clang), make, binutils y Python 3:

```sh
make -C entornoRTOS clean robustez
bash build.sh
pdflatex -interaction=nonstopmode -halt-on-error -output-directory slides slides/presentacion.tex
```

El segundo y tercer paso requieren TeX Live con IEEEtran, beamer, babel español, pgfplots, placeins y los paquetes declarados por cada archivo. No se necesitan librerías Python externas para la simulación y sus datos. `docs/mejora/manifest_paquete.json` registra SHA-256 de cada entrada antes de comprimir; el manifiesto se excluye de su propio hash.

`make robustez` encadena pruebas base, trazas, extractor por trabajo, resumen de configuraciones distintas, generadores y contrastes de duración/paso. Los resultados se escriben en `entornoRTOS/resultados/` y los derivados del artículo en `docs/rtos/`. La tabla comparativa de literatura es una síntesis documental, no salida del simulador.

Las versiones históricas de análisis o CSV no se deben mezclar con las nueve tablas vigentes. El contador heredado `max_block_ms` del visor mide la llamada completa y no equivale a la espera del mutex. Los costos y las prioridades locales son sintéticos; la simulación no ejecuta VxWorks ni código del vehículo.

Bibliografía: matriz CSV/XLSX y RIS preparados por DOI. La importación Mendeley y exportación institucional Scopus continúan pendientes. El mapa VOSviewer previo es histórico y no se usa en el artículo. No se han enviado datos a cuentas ni publicado materiales.
