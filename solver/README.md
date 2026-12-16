# Solver: brinkmanReactFoam (geplant, OpenFOAM v2406)

Abgeleitet von `simpleFoam`, zwei Ergänzungen:

1. **Brinkman-Term** im Impuls: `- fvm::Sp(alpha, U)` mit `alpha = alphaMax * chi` (bzw. RAMP-Interpolation wie in der Topologieoptimierung).
2. **Spezies-Transport** nach konvergierter Strömung:
   `fvm::div(phi, c) - fvm::laplacian(Deff, c) == - fvm::Sp(ks * mag(fvc::grad(chi)), c)`
   mit `Deff = D * (1 - chi) + Dsmall`.

Vorgehen: zuerst als `codedSource` in `system/fvOptions` prototypen (kein Kompilieren nötig), dann als eigener Solver mit `wmake` nach `$FOAM_USER_APPBIN`.
Zielversion siehe docs/decisions/0002 (Vorschlag: openfoam/2406 auf dem Cluster).
