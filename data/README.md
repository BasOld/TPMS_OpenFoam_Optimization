# Daten

- `raw/` – Originaldaten der 20 Messgeometrien (Umsatz über Zeit), unverändert.
- `processed/` – bereinigte Tabellen, aus `raw/` per Skript erzeugt.

Gewünschtes Format für `processed/geometries.csv`: eine Zeile je Geometrie mit TPMS-Typ, Zelllänge [m], Offset/Wandstärke, Porosität, spezifische Oberfläche [m²/m³], Katalysatorbeladung, Volumenstrom.
Gewünschtes Format für `processed/conversion.csv`: geometry_id, t [s], X [-].
