import fs from 'node:fs/promises';
import { Workbook, SpreadsheetFile } from '/home/diego/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root=new URL('../../',import.meta.url);
const data=JSON.parse(await fs.readFile(new URL('docs/mejora/corpus_para_matriz.json',root),'utf8'));
const wb=Workbook.create();
const sheets=[['Corpus vigente',data.revision],['Antecedentes',data.antecedentes]];
for(const [name,rows] of sheets){
 const s=wb.worksheets.add(name);const vals=[Object.keys(rows[0]),...rows.map(x=>Object.values(x))];
 const rng=s.getRangeByIndexes(0,0,vals.length,vals[0].length);rng.values=vals;
 rng.format.font={name:'Calibri',size:11};rng.format.wrapText=true;rng.format.verticalAlignment='top';rng.format.columnWidth=32;
 s.getRangeByIndexes(0,0,1,vals[0].length).format={fill:'#163982',font:{bold:true,color:'#FFFFFF'},rowHeight:36};
 s.getRangeByIndexes(1,0,rows.length,vals[0].length).format.rowHeight=125;
 s.getRange('A:A').format.columnWidth=8;s.getRange('C:C').format.columnWidth=48;s.getRange('E:E').format.columnWidth=12;
 if(name==='Antecedentes'){s.getRange('H:Y').format.columnWidth=50;s.getRangeByIndexes(1,0,rows.length,vals[0].length).format.rowHeight=220;}
 s.freezePanes.freezeRows(1);s.tables.add(rng,true,name==='Corpus vigente'?'CorpusVigente':'Antecedentes');
}
const s=wb.worksheets.add('Lectura');
s.getRange('A1:B8').values=[['Matriz RTOS • revisión 17/11/2026','Estado'],['Corpus vigente','10 artículos, ediciones 2022–2025; anclas revisadas en los PDFs locales'],['Antecedentes','Dong, Serra y Minaeva: conservados aparte; fichas históricas'],['País','País de afiliación de los autores, no nacionalidad ni lugar de obtención de todos los datos'],['Scopus','Acceso de este turno: Preview sin sesión institucional. Exportación antigua coincide con 5 de 10 DOI'],['Cuartil','Pendiente evidencia por revista, año y categoría. No implica prestigio individual del artículo'],['Mendeley','RIS preparado; importación en cuenta no realizada'],['VOSviewer','Mapa previo histórico: excluido de inferencias sobre los diez actuales']];
s.getRange('A1:B8').format.wrapText=true;s.getRange('A:A').format.columnWidth=30;s.getRange('B:B').format.columnWidth=90;s.getRange('A1:B8').format.rowHeight=44;s.getRange('A1:B1').format.fill='#DCE6F1';
await (await SpreadsheetFile.exportXlsx(wb)).save(new URL('fuentes/analisis_bibliografico/Matriz_revision_10_RTOS.xlsx',root).pathname);
const p=await wb.render({sheetName:'Lectura',range:'A1:B8',scale:1,format:'png'});
await fs.writeFile('/tmp/matriz_revision_preview.png',new Uint8Array(await p.arrayBuffer()));
console.log((await wb.inspect({kind:'sheet',include:'id,name',sheetId:'Corpus vigente',range:'A1:G3'})).ndjson);
for (const [range,name] of [['A1:F4','identidad'],['I1:N3','analisis']]) {
 const preview=await wb.render({sheetName:'Corpus vigente',range,scale:1,format:'png'});
 await fs.writeFile('/tmp/matriz_'+name+'.png',new Uint8Array(await preview.arrayBuffer()));
}
