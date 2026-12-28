"""The live demo of the docs (docs/src/components/magnetron_demo.py) in CPython."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pytest

from globalplasma import Magnetron

DEMO = Path(__file__).parents[4] / "docs" / "src" / "components" / "magnetron_demo.py"

pytestmark = [
    pytest.mark.skipif(not DEMO.is_file(), reason="needs a checkout"),
    pytest.mark.filterwarnings("ignore:.*placeholders, not data"),
]


@pytest.fixture(scope="module")
def demo():
    spec = importlib.util.spec_from_file_location("magnetron_demo", DEMO)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize(("current", "pressure"), [(2.0, 1.0), (20.0, 0.5)])
def test_the_demo_shows_the_state_of_the_magnetron(demo, current, pressure) -> None:
    result = demo.run(current=current, pressure=pressure)
    numbers = result["numbers"]
    device = Magnetron(pressure=pressure, wind_efficiency=demo.WIND)
    state = device.steady_state(current, numbers["Voltage (V)"])
    assert state.converged
    # the voltage makes the model carry the current of the slider
    carried = device.target_currents(state)["I_D"]
    assert carried == pytest.approx(current, rel=3e-3)
    density, te = state.densities["e"], state.electron_temperature
    assert numbers["Electron density (1e18 m^-3)"] == pytest.approx(
        density * 1e-18, rel=1e-5
    )
    assert numbers["Electron temperature (eV)"] == pytest.approx(te, rel=1e-5)
    marked = [figure["data"][1]["y"][0] for figure in result["figure"]]
    assert marked == pytest.approx([density, te, numbers["Voltage (V)"]], rel=1e-5)


@pytest.mark.slow
@pytest.mark.parametrize("pressure", [0.2, 5.0])
@pytest.mark.parametrize("current", [0.1, 50.0])
def test_the_corners_of_the_sliders(demo, current, pressure) -> None:
    result = demo.run(current=current, pressure=pressure)
    assert len(result["figure"]) == 3
    x = result["figure"][0]["data"][0]["x"]
    assert len(x) >= 5 and np.all(np.diff(x) > 0)
    if (current, pressure) == (50.0, 0.2):
        # the argon is used up: a message, no numbers and no marker
        assert result["text"].startswith("No steady state")
        assert result["numbers"] == {}
        assert all(len(figure["data"]) == 1 for figure in result["figure"])
    else:
        assert np.all(np.isfinite(list(result["numbers"].values())))
        assert all(len(figure["data"]) == 2 for figure in result["figure"])


@pytest.mark.slow
def test_the_curve_ends_only_where_the_current_is_out_of_reach(demo) -> None:
    for pressure in (0.5, 3.0, 5.0):
        carried = demo.curve(pressure)[0]
        if len(carried) == len(demo.CURRENTS):
            continue
        beyond = demo.CURRENTS[len(carried)]
        device = demo.magnetron(pressure)
        state = device.steady_state(beyond, demo.HIGHEST_VOLTAGE)
        assert device.target_currents(state)["I_D"] < beyond
