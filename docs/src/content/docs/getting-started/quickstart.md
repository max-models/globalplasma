---
title: Quickstart
description: A global model of an argon discharge with globalplasma.
---

First, ensure that `globalplasma` is [installed](/globalplasma/getting-started/installation/).
The executed form of this quickstart is the [Minimal setup](/globalplasma/examples/setup/) notebook.

## A global model

Species, reactions with rates from cross sections (averaged over a Maxwellian by
[plasmacoll](https://github.com/max-models/plasmacoll)), a chamber, and the power the
electrons absorb:

```python
import astropy.units as u
from plasmacoll import CrossSection
from plasmacoll.constants import ELECTRON_MASS

from globalplasma import ELECTRON, Chamber, GlobalModel, Reaction, Species

argon, argon_ion = Species.atomic("Ar", 39.948), Species.atomic("Ar+", 39.948, 1)
ionization = Reaction.from_cross_section(
    ("e", "Ar"),
    ("e", "e", "Ar+"),
    CrossSection.constant(2.0e-20, threshold=15.76),
    ELECTRON_MASS,
    electron_energy_loss=15.76,  # eV
)
model = GlobalModel(
    species=[ELECTRON, argon, argon_ion],
    reactions=[ionization],
    chamber=Chamber(volume=1 * u.L, wall_area="600 cm2", h_factor=0.5),
    power=100 * u.W,
    fixed={"Ar": "1e14 cm^-3"},
    gas_temperature="300 K",
)
state = model.steady_state()
print(state.electron_temperature, state.electron_density)  # eV, m^-3
print(state.power)  # every term of the electron energy balance, in W
```

See the [API reference](/globalplasma/api/globalplasma/) for every class and function.

## Profiling

globalplasma's coarse operations are [scope-profiler](https://github.com/max-models/scope-profiler)
regions (`globalplasma.main` here), tagged with the opt-in tag `globalplasma`: they are
off by default and cost a fraction of a microsecond per call. A code that profiles itself with
scope-profiler turns them on with the tag:

```python
import scope_profiler as sp

sp.setup(enable_tags=["globalplasma"])
```

or without editing the code, with `SCOPE_PROFILER_ENABLE_TAGS=globalplasma`,
`scope-profiler run --enable-tag globalplasma` or `enable_tags = ["globalplasma"]` in the
TOML configuration. New regions use `@sp.profile("globalplasma.<name>", tags=PROFILE_TAGS)`
with `PROFILE_TAGS` from the package's `_profiling` module.
