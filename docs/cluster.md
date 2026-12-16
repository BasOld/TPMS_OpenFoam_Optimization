# Cluster – relevante Module (Stand 2026-12-16)

| Zweck | Module |
|---|---|
| OpenFOAM (.com) | `openfoam/2406` (Vorschlag), `openfoam/2112` |
| OpenFOAM (.org) | `openfoam/10`, `openfoam/7-less-optimised-binaries`, `openfoam/6`, `openfoam/5` |
| Fluent | `fluent/2024R2`, `fluent/2023R1`, `fluent/2022R2`, `fluent/2021R1` (ca. 20 Läufe parallel) |
| Python | `python/3.11.5-gcc114-conda-24.1.1` (conda → environment.yml) |
| Compiler / MPI | `gcc/*`, `openmpi/mpi_thread_multiple/no_cuda/4.1.x`, `intel/mpi/*` |
| Postprocessing | `paraview/6.2.1/opengl2-renderer/osmesa` (headless), `.../gui` |
| Versionskontrolle | `git/2.48.1` |

## Offen
- Job-Scheduler (Slurm?), Partitionen, Kerne/Speicher pro Job, Walltime-Grenzen
- Mit welchen Modulen `openfoam/2406` gebaut ist (gcc/openmpi) – für das Kompilieren des eigenen Solvers mit `wmake` dieselben laden

## Erster Test auf dem Cluster
```bash
module load openfoam/2406
# ggf. Umgebung aktivieren, je nach Modul: source $FOAM_BASH  oder  . /pfad/etc/bashrc
foamVersion
simpleFoam -help | head
```
