# 0002 – Werkzeug: OpenFOAM oder Fluent (PyFluent + UDF)

- **Datum:** 2026-12-15, aktualisiert 2026-12-16
- **Status:** vorgeschlagen – OpenFOAM v2406, Bestätigung durch Bastian ausstehend

## Kontext
Brinkman-Penalisierung existiert bereits in Fluent. Für die BO werden viele Läufe (Hunderte) automatisiert auf dem Cluster gebraucht.

Cluster (2026-12-16): openfoam/2406 (openfoam.com) und openfoam/10 (openfoam.org) verfügbar; Fluent bis 2024R2 mit ca. 20 parallelen Läufen, evtl. mehr.

## Abwägung
- **Lizenzen:** 20 parallele Fluent-Läufe reichen für eine BO mit Batches von 4–10 Kandidaten. Lizenzen sind also kein K.-o.-Kriterium mehr, aber OpenFOAM bleibt ohne Obergrenze (z. B. Gitterstudien, Multi-Fidelity parallel zur BO).
- **Eigene Physik:** Transport + diffuse Wandreaktion sind in OpenFOAM wenige Zeilen C++ im eigenen Solver; in Fluent UDF (`DEFINE_SOURCE`, Gradienten von χ über UDS) – machbar, aber umständlicher zu debuggen.
- **Automatisierung:** OpenFOAM-Cases sind Textdateien (foamlib); Fluent über PyFluent ebenfalls skriptbar, aber mit Lizenz-Checkout und Session-Handling pro Lauf.
- **Einarbeitung:** Fluent bekannt, OpenFOAM neu.

## Vorschlag
OpenFOAM **v2406** (openfoam.com): neueste .com-Version auf dem Cluster, `fvOptions`/`codedSource` für schnelle Prototypen, eigener Solver mit `wmake`. Fluent bleibt Referenz (Phase 0) und Rückfallebene.

## Alternativen
- openfoam/10 (openfoam.org): ebenfalls aktuell, aber andere Struktur (`fvModels`, modulare Solver ab v11 nicht verfügbar) – kein Vorteil hier.
- PyFluent + UDF: sinnvoll, falls die OpenFOAM-Einarbeitung zu lange dauert.
