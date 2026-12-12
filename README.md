# Planificador Lircay — labores, clima y presupuesto

Prototipo del Laboratorio 1 (Inteligencia Artificial para la Gestión, MBA Universidad de Talca). Autora: Rosario Alcaíno.

Planificador semanal de labores agrícolas que:
- muestra el pronóstico de cada día y alerta las labores sensibles al clima (API Open-Meteo),
- marca los días con calor (máxima sobre el umbral) o helada (mínima bajo el umbral),
- importa el programa de aplicaciones exportado desde AgroTT (Excel o CSV), leído solo en el navegador,
- calcula el balance hídrico de la semana con la evapotranspiración de referencia (ET0 de Open-Meteo) para estimar el riego a reponer,
- proyecta el presupuesto semanal en pesos, convirtiendo UF y dólar (API mindicador.cl) y reajustando por IPC (tabla del SII obtenida por web scraping),
- funciona como libro de campo: cuando una labor no se cumple o se reprograma, pide el motivo y lo deja registrado con el clima de ese día.

La app tiene dos pestañas:

- **Planificación y libro de campo** (operación): tablero semanal, cumplimiento del plan (% cumplido, parciales, no cumplidas, atrasadas, reprogramaciones y días perdidos por clima, por semana, mes o temporada y por campo), motivos de no cumplimiento ordenados de mayor a menor, riego y libro de campo.
- **Presupuesto y proyección** (control de gestión): presupuesto de la temporada jul 2026 – jun 2027 por categoría y mes, real a la fecha, comprometido (labores planificadas) y proyección de cierre con su desviación; proyección de la semana y reajuste por IPC. El presupuesto precargado es **de ejemplo** y se reemplaza editándolo o cargando un CSV.

## Estructura

| Archivo | Qué es |
|---|---|
| `index.html` | La aplicación completa (HTML, CSS y JavaScript en un solo archivo) |
| `data/sii_utm_ipc_2026.csv` / `.json` | Resultado del web scraping de la tabla UTM/UTA/IPC 2026 del SII |
| `scraping/scraper_sii_consola.js` | Procedimiento de extracción usado (se pega en la consola del navegador sobre la página del SII) |
| `scraping/scraper_sii.py` | Mismo procedimiento en Python (requests + BeautifulSoup) |

## Fuentes

| Fuente | Tipo | Formato | Actualización | Restricciones |
|---|---|---|---|---|
| mindicador.cl/api | API REST pública, sin clave | JSON | Diaria (UF diaria, dólar en días hábiles) | Uso gratuito; sin consultas masivas |
| Open-Meteo (forecast + geocoding) | API REST pública, sin clave | JSON | Pronóstico actualizado varias veces al día | Gratis para uso no comercial; licencia CC BY 4.0 (citar la fuente) |
| SII, tabla UTM/UTA/IPC 2026 | Página web pública (scraping) | HTML, tabla `#table_export` | Mensual | Una sola consulta; sin inicio de sesión |

Ninguna fuente usa credenciales, así que no hay claves que esconder.

## Cómo probar

1. Abrir `index.html` publicado (URL de GitHub Pages) en una ventana privada.
2. Revisar que los tres indicadores de estado (mindicador.cl, Open-Meteo, Tabla SII) estén en verde con la hora de consulta.
3. Comparar la UF y el dólar con mindicador.cl, y el pronóstico con open-meteo.com.
4. Cambiar el estado de una labor a "No cumplida" o "Reprogramada": debe pedir el motivo y aparecer en el libro de campo.
5. Probar filtros (campo, estado, búsqueda), umbrales de lluvia, viento, calor y helada, y la búsqueda de otra localidad (por ejemplo "Talca").
6. En "Riego: balance hídrico de la semana", cambiar el Kc o la eficiencia y ver cómo cambia el riego sugerido.

Si una API no responde, la aplicación lo indica en rojo con un botón "Reintentar" y sigue funcionando con el resto.

Nota: al abrir `index.html` con doble clic (file://) la tabla del SII no carga, porque el navegador bloquea la lectura de archivos locales. En GitHub Pages funciona normal.

## Cómo publicar en GitHub Pages

1. En github.com, crear un repositorio **público** nuevo (por ejemplo `planificador-lircay`).
2. "Add file" → "Upload files" → arrastrar `index.html`, `README.md` y las carpetas `data` y `scraping` → "Commit changes".
3. Settings → Pages → Source: "Deploy from a branch" → Branch: `main`, carpeta `/ (root)` → Save.
4. Esperar 1 a 2 minutos. La URL queda como `https://<tu-usuario>.github.io/planificador-lircay/`.

## Limitaciones

- Los datos se guardan en el navegador de quien usa la app (localStorage): no se comparten entre personas ni equipos, salvo con el respaldo JSON.
- Las labores precargadas y sus montos son de ejemplo.
- El pronóstico corresponde a un punto (Pelarco), no a cada cuartel.
- Los umbrales de lluvia, viento, calor (32 °C) y helada (0 °C) son referenciales.
- La importación de AgroTT se hace con el archivo exportado (no hay conexión directa: AgroTT requiere inicio de sesión y una clave no puede quedar en una página pública). La exportación no trae costos, así que se ingresan en cada labor. Los datos importados quedan solo en el navegador de quien carga el archivo; el repositorio no contiene datos de AgroTT.
- La proyección de cierre usa una regla simple: meses cerrados = gasto contable; mes en curso y siguientes = el mayor entre lo presupuestado y lo ejecutado más lo planificado. No considera cambios de precio ni de tipo de cambio.
- El presupuesto y el gasto contable precargados son de ejemplo (montos inventados); los reales de Lircay no se publican.
- El balance hídrico usa supuestos editables: Kc 1,00 y eficiencia de riego 90%. Considera aprovechable toda la lluvia de la semana (con lluvias intensas parte escurre) y no reemplaza la medición de humedad de suelo.
