# Planificador Lircay — labores, clima y presupuesto

Prototipo del Laboratorio 1 (Inteligencia Artificial para la Gestión, MBA Universidad de Talca). Autora: Rosario Alcaíno.

Planificador semanal de labores agrícolas que:
- muestra el pronóstico de cada día y alerta las labores sensibles al clima (API Open-Meteo),
- marca los días con calor (máxima sobre el umbral) o helada (mínima bajo el umbral),
- importa el programa de aplicaciones exportado desde AgroTT (Excel o CSV), leído solo en el navegador,
- calcula el balance hídrico de la semana con la evapotranspiración de referencia (ET0 de Open-Meteo) para estimar el riego a reponer,
- proyecta el presupuesto semanal en pesos, convirtiendo UF y dólar (API mindicador.cl) y reajustando por IPC (tabla del SII obtenida por web scraping),
- funciona como libro de campo: cuando una labor no se cumple o se reprograma, pide el motivo y lo deja registrado con el clima de ese día.

Un selector "Ver montos en" muestra todo en pesos o en dólares: los montos del planificador se pasan a USD al dólar observado del día y los del presupuesto a pesos al TC del presupuesto.

Arriba, **"Resumen de la semana"** presenta la semana en frases breves: cuántas labores hay, cuánto se avanzó (y si se cumple la meta), labores con fecha pasada sin anotar, días con lluvia o viento que ponen en riesgo una aplicación, calor o helada, riego sugerido y pendientes abiertos. La pestaña de presupuesto parte igual, con el **"Resumen del presupuesto de la temporada"**: cuánto se gastaría al terminar la temporada contra el presupuesto, cuánto se lleva gastado, las cuentas que más se pasarían o quedarían bajo y el efecto del dólar. Los términos técnicos se reemplazaron por palabras simples (por ejemplo, "gasto esperado al terminar" en vez de "proyección de cierre") y las explicaciones de cálculo quedan en "¿Cómo se calcula…?". Lo de uso diario queda a la vista y lo de consulta (tablas de detalle, libro de campo, ajustes, carga de datos) va en secciones plegables que se abren con un clic.

- **Registro rápido del día**: se elige el día y se marca el avance de cada labor con un toque (0, 25, 50, 75 o ✓ 100%), o "No se hizo" / "Otra fecha", que piden el motivo para el libro de campo. Funciona bien en el celular.
- **Gráficos interactivos** (al pasar el mouse o tocar muestran el detalle): cumplimiento a la fecha por semana, con meta opcional (clic en una columna lleva a esa semana); gasto acumulado de la temporada, presupuesto contra proyección, separando lo real de lo proyectado; y desviación proyectada al cierre por grupo o por las 10 cuentas con más desviación. Cada gráfico tiene su tabla de detalle.

La app tiene tres pestañas:

- **Semana** (operación): tablero semanal, avance (%) de cada labor (al llegar a 100% queda cumplida), cumplimiento por semana (avance promedio de lo programado y de lo que ya debía estar hecho, con cumplidas, parciales, no cumplidas y reprogramadas que salieron de la semana), cumplimiento del plan (% cumplido, parciales, no cumplidas, atrasadas, reprogramaciones y días perdidos por clima, por semana, mes o temporada y por campo), motivos de no cumplimiento ordenados de mayor a menor, riego y libro de campo.
- **Presupuesto** (control de gestión): presupuesto de la temporada jul 2026 – jun 2027 **en USD por cuenta** (mismos grupos y cuentas del control de presupuesto: Remuneraciones, OPEX G&A, OPEX agrícola, Capex), con TC de presupuesto editable. Muestra real a la fecha, comprometido (labores planificadas), proyección de cierre y desviación por cuenta y por mes; el efecto tipo de cambio (gasto real en USD contra el mismo gasto en pesos al TC del presupuesto); y la asignación de cada categoría de labor a una cuenta. Los montos precargados son **de ejemplo**; los reales se cargan con un CSV (codigo; cuenta; grupo; moneda; tipo; meses; total) y quedan solo en el navegador. También incluye la proyección de la semana en pesos y el reajuste por IPC.
- **Pendientes** (seguimiento): lista de temas por resolver con área, prioridad, responsable (cargo) y fecha compromiso; se cierran indicando cómo se resolvieron o se anulan con motivo, y guardan el historial de seguimiento. La app sugiere avisos a partir de los datos (labores atrasadas, riesgo climático próximo, aplicaciones sin costo, cuentas que proyectan sobre presupuesto, mes contable incompleto) que se pueden convertir en pendientes. Se exportan a CSV.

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
- La proyección de cierre usa una regla simple: hasta el mes de cierre contable (automático o elegido) se toma el gasto contable; desde ahí, el mayor entre lo presupuestado y lo ejecutado más lo planificado. Si en los meses cerrados se gastó menos por desfase (gasto que se correrá a meses siguientes), la proyección lo muestra como ahorro. Las labores en pesos se pasan a USD al TC del presupuesto; la diferencia con el dólar del día se muestra como efecto tipo de cambio. El cumplimiento semanal pondera cada labor por su costo presupuestado (se puede cambiar a "cada labor igual"); las labores sin costo, como las importadas de AgroTT sin monto, no pesan hasta que se les asigne uno. Cada categoría de labor se asigna a una sola cuenta, aunque una aplicación real combine servicio y producto.
- El presupuesto y el gasto contable precargados son de ejemplo (montos inventados); los reales de Lircay no se publican.
- El balance hídrico usa supuestos editables: Kc 1,00 y eficiencia de riego 90%. Considera aprovechable toda la lluvia de la semana (con lluvias intensas parte escurre) y no reemplaza la medición de humedad de suelo.
