# CLAUDE.md – Kontext für Claude Code

## Projekt
Folgeprojekt zur Dissertation von Bastian Oldach (Laboratory of Equipment Design, TU Dortmund; Diss zur Topologieoptimierung von Mikrofluidik mit SLA-3D-Druck, abgegeben).
Ziel: TPMS-Strukturen mit immobilisiertem Pd-Monolayer für die Suzuki-Kupplung simulieren und per Bayesian Optimization gezielt auswählen.

## Methodische Festlegungen
- Fictitious Domain / Brinkman-Penalisierung, χ = 1 im Feststoff, 0 im Fluid. Bisher in Ansys Fluent (pressure-based coupled) umgesetzt; Port nach OpenFOAM.
- Strömung stationär, inkompressibel, isotherm; verdünnte Lösung → Einwegkopplung (Strömung einmal, dann Transport).
- Wandreaktion als volumetrischer Quellterm in der diffusen Grenzschicht: S = -k_s · |∇χ| · c. Diffusivität im Feststoff ≈ 0, D_eff = D·(1-χ) + ε.
- Kinetik: reduziertes Modell (1. Ordnung bzw. Langmuir-Hinshelwood bzgl. Arylhalogenid), Parameter global über die 20 Messgeometrien gefittet. Immer auch die Grenzfälle transportlimitiert / kinetisch limitiert rechnen.
- Druckbarkeit (SLA: minimale Wandstärke, minimale Porengröße) ist harte Nebenbedingung der BO.

## Cluster (Stand 2026-12-16, Details in docs/cluster.md)
- OpenFOAM-Module: openfoam/2406 (openfoam.com, neueste .com), openfoam/10 (openfoam.org), dazu ältere (2112, 7, 6, 5, 2.x).
- Fluent: fluent/2024R2 u. ä.; ca. 20 Fluent-Läufe parallel möglich, evtl. mehr.
- Vorschlag (ADR 0002): OpenFOAM v2406 als Hauptwerkzeug (fvOptions/codedSource, Solver mit wmake), Fluent als Referenz und Rückfallebene.

## Offene Punkte (vor Festlegung nachfragen, nicht raten)
- ADR 0002 bestätigen (OpenFOAM v2406).
- Zeitachse der Messdaten: Batch-Reaktionszeit oder Betriebsdauer im Durchfluss?
- Job-Scheduler auf dem Cluster (Slurm?) und Partitionen/Kerne pro Job.

## Konventionen
- Python ≥ 3.11, Code in `src/tpms/`, Tests in `tests/` (pytest).
- Einheiten SI. Geometrieparameter immer in Metern.
- Rohdaten in `data/raw/` nie verändern; abgeleitete Daten nach `data/processed/`.
- Jede methodische Entscheidung als ADR in `docs/decisions/` (Nummer, Datum, Kontext, Entscheidung, Alternativen).
- Simulationsläufe nach `runs/<kandidat-id>/`, Ergebnisse in eine zentrale Tabelle (`runs/results.parquet`).
- Abbildungen im Farbschema der Diss halten.
