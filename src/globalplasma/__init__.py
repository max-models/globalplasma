"""Global (0D) models of low-temperature plasmas.

A global model balances, averaged over a chamber, the density of every species and the
electron energy (and optionally the gas temperature): the reactions, the losses to the
walls, the feed and pumping of the gases and external sources such as a fast beam.
Reactions take their rates from plasmacoll's cross sections, the same data its Monte Carlo
collisions use, so a fluid and a kinetic model of the same plasma differ in their physics,
not their data.

`GlobalModel` is the model, `Reaction` and `Species` its parts, `Chamber` and `Cusp` the
geometry and the losses (`globalplasma.global_model`). `RFDriver` is a 0D RF driver: a global
model of its plasma and a transformer model of the coil's coupling, giving the coil current
and the RF power transfer efficiency (`globalplasma.driver`). `Magnetron` is the pulsed
magnetron closures on a global model (`globalplasma.magnetron`), and `IonizationRegion` the
ionization region model of a HiPIMS pulse, fitted to a measured discharge current
(`globalplasma.irm`). `globalplasma.neutralizer` is the plasma of a gas- or beam-driven
neutralizer, and `globalplasma.cr` the reaction sets of OpenCR's collisional-radiative
models.

The solves, time steps and runs carry scope-profiler regions tagged ``"globalplasma"``,
an opt-in tag: they record nothing unless an application enables it, e.g. with
``scope_profiler.setup(enable_tags=["globalplasma"])``.
"""

from importlib.metadata import PackageNotFoundError, version

import scope_profiler as sp

from globalplasma._profiling import PROFILE_TAGS
from globalplasma.driver import Coil, DriverState, RFDriver
from globalplasma.global_model import (
    Chamber,
    Cusp,
    GasTemperature,
    GlobalModel,
    GlobalState,
    VolumeSource,
    WallReaction,
)
from globalplasma.irm import IonizationRegion
from globalplasma.magnetron import MATERIALS, Magnetron, TargetMaterial
from globalplasma.reactions import Reaction
from globalplasma.species import ELECTRON, Species

try:
    __version__ = version("globalplasma")
except PackageNotFoundError:  # not installed, e.g. run from a source tree
    __version__ = "0.0.0+unknown"

__all__ = [
    "ELECTRON",
    "MATERIALS",
    "Chamber",
    "Coil",
    "Cusp",
    "DriverState",
    "GasTemperature",
    "GlobalModel",
    "GlobalState",
    "IonizationRegion",
    "Magnetron",
    "RFDriver",
    "Reaction",
    "Species",
    "TargetMaterial",
    "VolumeSource",
    "WallReaction",
]

# The decorated functions pick the tag up, so registering after the imports is in time.
sp.register_opt_in_tag(*PROFILE_TAGS)
