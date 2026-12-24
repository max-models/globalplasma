"""Draw the still figure of the live demo page: the voltage against the discharge current.

The curves of the demo (``docs/src/components/magnetron_demo.py``) at three pressures, for
readers without Python in the browser. Rerun with ``make docs-demo-figure``; it writes
``docs/src/assets/magnetron-demo.svg``.
"""

import sys
from pathlib import Path

import matplotlib
import plasma_plots

matplotlib.use("Agg")
DOCS = Path(__file__).parent
sys.path.insert(0, str(DOCS / "src" / "components"))
from magnetron_demo import curve  # noqa: E402

with plasma_plots.figure(1, 1) as fig:
    for pressure in (0.2, 1.0, 5.0):
        current, voltage, _, _ = curve(pressure)
        fig[0].plot(current, voltage, marker="o", label=f"{pressure:g} Pa")
    fig[0].set_xscale("log")
    fig[0].set_xlabel("discharge current (A)")
    fig[0].set_ylabel("voltage (V)")
    fig[0].legend()
    fig[0].figure.savefig(
        DOCS / "src" / "assets" / "magnetron-demo.svg",
        facecolor="white",
        metadata={"Date": None},
    )
