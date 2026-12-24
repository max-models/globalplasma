"""The live demo of the docs: the 0D magnetron against the discharge current.

`globalplasma.magnetron.Magnetron` gives the dc state for a discharge current and a voltage.
Its own ion current to the target rises with the voltage, so one voltage makes the two currents
agree: that is the operating point shown. It runs in the browser (Pyodide); `run` takes the
values of the sliders and returns the figures.
"""

import warnings
from functools import lru_cache

import numpy as np

from globalplasma import Magnetron

CURRENTS = np.geomspace(0.1, 50.0, 8)  # A, the range of the slider
HIGHEST_VOLTAGE = 2000.0  # V: above it the current counts as out of reach
WIND = 0.3  # argon atoms pushed out per sputtered atom, a placeholder


def magnetron(pressure):
    """The titanium magnetron of the demo at a pressure in Pa (placeholder yields)."""
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message=".*placeholders, not data")
        return Magnetron(pressure=pressure, wind_efficiency=WIND)


def operating_point(device, current, voltage=500.0, start=None, tolerance=2e-3):
    """The voltage at which the model carries ``current``, and the state, or ``None``.

    The model's current goes nearly as a power of the voltage: each trial takes the power from
    the last two. ``None`` if no voltage up to ``HIGHEST_VOLTAGE`` carries the current.
    """
    power, last = 1.0, None
    for _ in range(12):
        state = device.steady_state(current, voltage, start)
        if not state.converged:
            return None
        start = state
        excess = np.log(device.target_currents(state)["I_D"] / current)
        if abs(excess) < tolerance:
            return voltage, state
        if last is not None:
            power = (excess - last[1]) / np.log(voltage / last[0])
        if voltage >= HIGHEST_VOLTAGE and excess < 0 or power < 0.02:
            return None
        last = voltage, excess
        voltage = min(voltage * np.exp(-excess / power), HIGHEST_VOLTAGE)
    return None


@lru_cache(maxsize=32)
def curve(pressure):
    """Current, voltage, density and electron temperature up to the last current carried."""
    device = magnetron(pressure)
    rows, voltage, state = [], 500.0, None
    for current in CURRENTS:
        point = operating_point(device, current, voltage, state)
        if point is None:
            break
        voltage, state = point
        rows.append(
            (current, voltage, state.densities["e"], state.electron_temperature)
        )
    return np.array(rows).reshape(-1, 4).T


def _figure(x, y, point, title, log=False):
    """One quantity against the current, the chosen current marked."""
    data = [{"x": x, "y": y, "mode": "lines+markers", "marker": {"size": 5}}]
    if point is not None:
        data.append(
            {
                "x": [point[0]],
                "y": [point[1]],
                "mode": "markers",
                "marker": {"size": 11},
            }
        )
    return {
        "data": data,
        "layout": {
            "xaxis": {"title": {"text": "discharge current (A)"}, "type": "log"},
            "yaxis": {"title": {"text": title}, "type": "log" if log else "linear"},
            "showlegend": False,
        },
    }


def run(current=2.0, pressure=1.0):
    """The electron density, electron temperature and voltage against the discharge current.

    Args:
        current: Discharge current (A), marked on the curves.
        pressure: Argon pressure (Pa).

    Returns:
        The three figures, the numbers at the chosen current and a sentence.
    """
    current, pressure = float(current), float(pressure)
    currents, voltages, densities, temperatures = curve(pressure)
    # start from the point of the curve below the chosen current
    below = max(int(np.searchsorted(currents, current)) - 1, 0)
    guess = voltages[below] if len(voltages) else 500.0
    device = magnetron(pressure)
    point = operating_point(device, current, guess)
    marks = [None, None, None]
    if point is None:
        numbers = {}
        text = (
            f"No steady state: at {pressure:.3g} Pa no voltage up to "
            f"{HIGHEST_VOLTAGE:.0f} V carries {current:.3g} A. The argon of the ionization "
            "region is used up; raise the pressure or lower the current."
        )
    else:
        voltage, state = point
        density, te = state.densities["e"], state.electron_temperature
        argon = device.diagnostics(state)["rarefaction"]
        marks = [(current, density), (current, te), (current, voltage)]
        numbers = {
            "Voltage (V)": voltage,
            "Electron density (1e18 m^-3)": density * 1e-18,
            "Electron temperature (eV)": te,
            "Argon left in the region (%)": 100.0 * argon,
        }
        text = (
            f"At {pressure:.3g} Pa, {current:.3g} A need {voltage:.0f} V in this model."
        )
    figures = [
        _figure(currents, densities, marks[0], "electron density (m^-3)", log=True),
        _figure(currents, temperatures, marks[1], "electron temperature (eV)"),
        _figure(currents, voltages, marks[2], "voltage (V)"),
    ]
    return {"figure": figures, "numbers": numbers, "text": text}
