import numpy as np

from tpms.geometry import cell_centres, indicator, level_set, porosity


def test_gyroid_network_zero_offset_is_half_porous():
    X, Y, Z = cell_centres((48, 48, 48), (1e-3, 1e-3, 1e-3))
    chi = indicator(level_set("gyroid", X, Y, Z, 1e-3), offset=0.0)
    assert abs(porosity(chi) - 0.5) < 0.02


def test_offset_increases_porosity():
    X, Y, Z = cell_centres((32, 32, 32), (1e-3, 1e-3, 1e-3))
    f = level_set("schwarz_p", X, Y, Z, 1e-3)
    assert porosity(indicator(f, 0.5)) > porosity(indicator(f, 0.0))


def test_smoothed_indicator_in_unit_range():
    X, Y, Z = cell_centres((16, 16, 16), (1e-3, 1e-3, 1e-3))
    chi = indicator(level_set("diamond", X, Y, Z, 1e-3), 0.0, eps=0.1)
    assert np.all((chi >= 0) & (chi <= 1))
