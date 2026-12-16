# tpms-suzuki-foam

Automatisierter Simulations-Workflow für TPMS-Mikroreaktoren mit immobilisiertem Pd-Katalysator (Suzuki-Kupplung).

**Idee:** TPMS-Geometrien werden als Indikatorfeld χ (Fictitious Domain, Brinkman-Penalisierung) auf ein kartesisches Gitter geschrieben, die Strömung wird einmal gelöst, danach Stofftransport mit Wandreaktion über eine diffuse Grenzschicht (Quellterm ∝ |∇χ|). Bayesian Optimization wählt, welche Geometrien simuliert werden.

## Struktur

```
src/tpms/        Python-Paket: Geometrie (TPMS → χ-Feld), Case-Generierung, Auswertung, BO
solver/          Eigener OpenFOAM-Solver (Brinkman + Spezies-Transport) – Version noch festzulegen
cases/template/  OpenFOAM-Case-Vorlage, wird pro Kandidat kopiert und befüllt
data/            Experimentelle Daten (20 Geometrien, Umsatz über Zeit) – Rohdaten nie überschreiben
runs/            Simulationsergebnisse (nicht im Git, siehe .gitignore)
docs/decisions/  Entscheidungsprotokoll (ADR), gespiegelt im Obsidian-Vault
notebooks/       Explorative Auswertung
```

## Phasen

0. Fluent-Referenzfall in OpenFOAM nachrechnen (Verifikation Brinkman)
1. Wandreaktion über diffuse Grenzschicht validieren (Graetz/Lévêque, body-fitted Referenz)
2. Regime-Diagnose + globaler Kinetik-Fit an den 20 Geometrien (Hold-out ~6)
3. Pipeline automatisieren (Python-Orchestrierung, Cluster/Slurm)
4. BO koppeln (Multi-Objective, Multi-Fidelity, Druckbarkeit als Constraint)
5. Optima drucken und experimentell validieren

## Schnellstart

```bash
conda env create -f environment.yml
conda activate tpms-suzuki
python -m tpms.geometry --type gyroid --cell 2e-3 --offset 0.0 --n 64 --out cases/template/0/chi
```
