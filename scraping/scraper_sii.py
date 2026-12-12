"""
Extracción (web scraping) de la tabla UTM / UTA / IPC 2026 publicada por el SII.

Página: https://www.sii.cl/valores_y_fechas/utm/utm2026.htm  (pública, sin inicio de sesión)
Tabla:  <table id="table_export">

Uso (requiere Python 3 y: pip install requests beautifulsoup4):
    python scraper_sii.py
Genera: sii_utm_ipc_2026.csv y sii_utm_ipc_2026.json en la carpeta actual.

Se hace UNA sola consulta a la página (sin consultas masivas).
"""
import csv
import datetime as dt
import json

import requests
from bs4 import BeautifulSoup

URL = "https://www.sii.cl/valores_y_fechas/utm/utm2026.htm"
COLS = ["mes", "utm", "uta", "ipc_puntos", "var_mensual_pct", "var_acumulada_pct", "var_12m_pct"]
MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto",
         "Septiembre", "Octubre", "Noviembre", "Diciembre"]


def a_numero(texto):
    """'69.751' -> 69751 ; '109,71' -> 109.71 ; '' -> None (formato chileno)."""
    t = texto.strip()
    if not t:
        return None
    return float(t.replace(".", "").replace(",", "."))


def main():
    resp = requests.get(URL, timeout=30, headers={"User-Agent": "Laboratorio MBA UTalca (uso academico)"})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    tabla = soup.find("table", id="table_export")
    if tabla is None:
        raise SystemExit("No se encontró la tabla #table_export: la página pudo cambiar de formato.")

    datos = []
    for fila in tabla.find_all("tr"):
        celdas = [c.get_text(strip=True) for c in fila.find_all(["td", "th"])]
        if not celdas or celdas[0] not in MESES:
            continue  # salta los encabezados
        registro = {"anio": 2026, "mes_num": MESES.index(celdas[0]) + 1, "mes": celdas[0]}
        for col, valor in zip(COLS[1:], celdas[1:]):
            registro[col] = a_numero(valor)
        datos.append(registro)

    meta = {"fuente": "SII - Valores UTM, UTA e IPC 2026", "url": URL,
            "tabla_html": "table#table_export", "fecha_extraccion": dt.date.today().isoformat()}
    with open("sii_utm_ipc_2026.json", "w", encoding="utf-8") as f:
        json.dump({"meta": meta, "datos": datos}, f, ensure_ascii=False, indent=1)
    with open("sii_utm_ipc_2026.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=["anio", "mes_num"] + COLS, delimiter=";")
        w.writeheader()
        w.writerows(datos)
    print(f"OK: {len(datos)} meses extraídos de {URL}")


if __name__ == "__main__":
    main()
