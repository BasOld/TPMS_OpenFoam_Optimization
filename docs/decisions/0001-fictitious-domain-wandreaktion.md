# 0001 – Fictitious Domain mit Wandreaktion über diffuse Grenzschicht

- **Datum:** 2026-12-15
- **Status:** angenommen (vorbehaltlich Validierung in Phase 1)

## Kontext
Viele TPMS-Geometrien sollen automatisiert simuliert werden. Body-fitted Vernetzung (STL → snappyHexMesh) ist fehleranfällig und schwer zu automatisieren. Der Pd-Katalysator sitzt als Monolayer auf der Oberfläche.

## Entscheidung
Brinkman-Penalisierung auf kartesischem Gitter; Oberflächenreaktion als Volumenquelle ∝ |∇χ| in der diffusen Grenzschicht.

## Alternativen
- Body-fitted Gitter mit echter Wand-Randbedingung: genauer, aber Vernetzung pro Kandidat. Wird als Referenz für die Validierung genutzt.
- Immersed Boundary mit scharfer Grenzfläche: aufwendig zu implementieren.

## Risiken
Ergebnis hängt von Interface-Breite und Gitterauflösung ab → Konvergenzstudie Pflicht.
