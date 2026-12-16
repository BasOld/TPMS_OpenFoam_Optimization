"""TPMS als implizite Funktionen und Export des Indikatorfelds chi für OpenFOAM.

chi = 1 im Feststoff, 0 im Fluid. Zellreihenfolge wie bei einem einzelnen
blockMesh-Block: x läuft am schnellsten, dann y, dann z.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np

TWO_PI = 2.0 * np.pi


def gyroid(x, y, z):
    return np.sin(x) * np.cos(y) + np.sin(y) * np.cos(z) + np.sin(z) * np.cos(x)


def schwarz_p(x, y, z):
    return np.cos(x) + np.cos(y) + np.cos(z)


def diamond(x, y, z):
    return (np.sin(x) * np.sin(y) * np.sin(z)
            + np.sin(x) * np.cos(y) * np.cos(z)
            + np.cos(x) * np.sin(y) * np.cos(z)
            + np.cos(x) * np.cos(y) * np.sin(z))


TPMS = {"gyroid": gyroid, "schwarz_p": schwarz_p, "diamond": diamond}


def level_set(kind: str, X, Y, Z, cell: float) -> np.ndarray:
    """Wert der TPMS-Funktion an den Punkten (X, Y, Z) in Metern."""
    k = TWO_PI / cell
    return TPMS[kind](k * X, k * Y, k * Z)


def indicator(f: np.ndarray, offset: float, mode: str = "network",
              thickness: float = 0.3, eps: float = 0.0) -> np.ndarray:
    """chi aus dem Level-Set.

    mode="network": Feststoff wo f > offset.
    mode="sheet":   Feststoff wo |f - offset| < thickness/2.
    eps > 0 glättet die Kante (tanh-Profil) – für die diffuse Grenzschicht.
    """
    if mode == "network":
        phi = f - offset
    elif mode == "sheet":
        phi = thickness / 2.0 - np.abs(f - offset)
    else:
        raise ValueError(mode)
    if eps > 0:
        return 0.5 * (1.0 + np.tanh(phi / eps))
    return (phi > 0).astype(float)


def cell_centres(n: tuple[int, int, int], size: tuple[float, float, float]):
    nx, ny, nz = n
    Lx, Ly, Lz = size
    xs = (np.arange(nx) + 0.5) * Lx / nx
    ys = (np.arange(ny) + 0.5) * Ly / ny
    zs = (np.arange(nz) + 0.5) * Lz / nz
    # indexing="ij" + Fortran-Reihenfolge beim Ausschreiben -> x am schnellsten
    return np.meshgrid(xs, ys, zs, indexing="ij")


def write_openfoam_scalar(path: Path, values: np.ndarray, name: str = "chi") -> None:
    """Schreibt ein volScalarField (dimensionslos) mit nonuniform internalField."""
    flat = values.ravel(order="F")
    header = f"""FoamFile
{{
    format      ascii;
    class       volScalarField;
    object      {name};
}}

dimensions      [0 0 0 0 0 0 0];

internalField   nonuniform List<scalar>
{flat.size}
(
"""
    body = "\n".join(f"{v:.6g}" for v in flat)
    footer = """
)
;

boundaryField
{
    ".*"
    {
        type            zeroGradient;
    }
}
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(header + body + footer)


def porosity(chi: np.ndarray) -> float:
    return float(1.0 - chi.mean())


def main() -> None:
    p = argparse.ArgumentParser(description="TPMS -> chi-Feld für OpenFOAM")
    p.add_argument("--type", choices=TPMS, default="gyroid")
    p.add_argument("--cell", type=float, required=True, help="Zelllänge in m")
    p.add_argument("--cells", type=int, default=1, help="Einheitszellen je Richtung")
    p.add_argument("--offset", type=float, default=0.0)
    p.add_argument("--mode", choices=["network", "sheet"], default="network")
    p.add_argument("--thickness", type=float, default=0.3)
    p.add_argument("--eps", type=float, default=0.0, help="Glättung des Interface")
    p.add_argument("--n", type=int, default=64, help="Gitterzellen je Einheitszelle")
    p.add_argument("--out", type=Path, required=True)
    a = p.parse_args()

    L = a.cell * a.cells
    n = a.n * a.cells
    X, Y, Z = cell_centres((n, n, n), (L, L, L))
    f = level_set(a.type, X, Y, Z, a.cell)
    chi = indicator(f, a.offset, a.mode, a.thickness, a.eps)
    write_openfoam_scalar(a.out, chi)
    print(f"{a.type}: {n}^3 Zellen, Porosität {porosity(chi):.3f} -> {a.out}")


if __name__ == "__main__":
    main()
