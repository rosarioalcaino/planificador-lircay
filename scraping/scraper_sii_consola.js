// Extracción de la tabla UTM/UTA/IPC 2026 del SII SIN instalar nada.
// 1) Abrir https://www.sii.cl/valores_y_fechas/utm/utm2026.htm
// 2) F12 > pestaña "Consola" > pegar este código > Enter
// 3) Se descarga sii_utm_ipc_2026.csv
// (Este fue el procedimiento usado el 12-12-2026 para generar data/sii_utm_ipc_2026.csv)
(() => {
  const tabla = document.querySelector('#table_export');
  if (!tabla) { console.error('No se encontró #table_export'); return; }
  const meses = ['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre'];
  const filas = [...tabla.rows]
    .map(r => [...r.cells].map(c => c.innerText.trim()))
    .filter(c => meses.includes(c[0]));
  const enc = 'mes;utm;uta;ipc_puntos;var_mensual_pct;var_acumulada_pct;var_12m_pct';
  const csv = '﻿' + [enc, ...filas.map(f => f.join(';'))].join('\n');
  console.table(filas);
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([csv], { type: 'text/csv' }));
  a.download = 'sii_utm_ipc_2026.csv';
  a.click();
})();
