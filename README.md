# globalplasma


<!-- README.md is generated from README.qmd: edit the .qmd and run `make readme`. -->

[![Tests](https://github.com/max-models/globalplasma/actions/workflows/test_pytest.yml/badge.svg)](https://github.com/max-models/globalplasma/actions/workflows/test_pytest.yml)
[![Static
analysis](https://github.com/max-models/globalplasma/actions/workflows/static_analysis.yml/badge.svg)](https://github.com/max-models/globalplasma/actions/workflows/static_analysis.yml)
[![Docs](https://github.com/max-models/globalplasma/actions/workflows/docs.yml/badge.svg)](https://max-models.github.io/globalplasma/)
[![codecov](https://codecov.io/gh/max-models/globalplasma/branch/main/graph/badge.svg)](https://codecov.io/gh/max-models/globalplasma)
[![PyPI](https://img.shields.io/pypi/v/globalplasma.png)](https://pypi.org/project/globalplasma/)
[![Python](https://img.shields.io/pypi/pyversions/globalplasma.png)](https://pypi.org/project/globalplasma/)

Global (0D) models of low-temperature plasmas.

- **Global model** (`GlobalModel`): the density of every species, the
  electron energy and optionally the gas temperature, balanced over the
  volume of a chamber. Reactions, ions leaving through the walls at the
  Bohm speed and through magnetic cusps, neutral wall reactions, gas
  feed and pumping, and volume sources such as a fast beam. Steady
  states in seconds, and scans that continue from one steady state to
  the next.
- **RF driver** (`RFDriver`): a global model of a driver plasma and a
  transformer model of the coil’s coupling, giving the coil current and
  the RF power transfer efficiency.
- **Magnetron and ionization region model** (`Magnetron`,
  `IonizationRegion`): the pulsed magnetron closures on a global model,
  and the time-dependent model of the ionization region of a HiPIMS
  pulse (cold and hot electrons, argon and metal species,
  back-attraction), fitted to a measured discharge current.
- **Neutralizer** (`globalplasma.neutralizer`): the charge states of a
  fast beam and the plasma it makes in a gas-filled channel.
- **Reaction sets** (`globalplasma.cr`): effective rates from OpenCR’s
  collisional-radiative models.

Reactions take their rates from
[plasmacoll](https://github.com/max-models/plasmacoll)’s cross sections
averaged over a Maxwellian, the data its Monte Carlo collisions use.
Results are labelled xarray datasets.

``` python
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
    electron_energy_loss=15.76,
)
model = GlobalModel(
    species=[ELECTRON, argon, argon_ion],
    reactions=[ionization],
    chamber=Chamber(volume=1 * u.L, wall_area="600 cm2", h_factor=0.5),
    power=100 * u.W,
    fixed={"Ar": "1e14 cm^-3"},
)
state = model.steady_state()
```

Documentation: <https://max-models.github.io/globalplasma/>

## Install

With [uv](https://docs.astral.sh/uv/):

``` bash
uv add globalplasma           # in a project
make install                  # in a clone: uv sync --extra dev, plus the pre-commit hooks
```

The `cr` extra adds OpenCR; the `test`, `docs` and `dev` extras install
the test runner, the documentation tooling and the linters.

## Development

Formatting and linting use [ruff](https://docs.astral.sh/ruff/), type
checking [pyright](https://microsoft.github.io/pyright/), run by
[pre-commit](https://pre-commit.com/) and in CI:

``` bash
make lint     # the pre-commit hooks on every file, and pyright
make test     # pytest with coverage
```

## Build docs

The documentation in `docs/` is an Astro + Starlight site: hand-written
pages, the notebooks in `tutorials/` executed and published as pages,
complete Python scripts in `examples/` published with their plots, and
the API reference generated from the docstrings. It needs Node 22 or
newer.

``` bash
make docs-install     # npm packages and the Python docs extra
make docs-notebooks   # execute tutorials/*.ipynb and convert them to pages
make docs-examples    # run examples/*.py and publish their plots
make docs-dev         # live preview at http://localhost:4321/globalplasma/
make docs-build       # the static site in docs/dist
```

## Build the README

`README.md` is rendered from `README.qmd` with
[Quarto](https://quarto.org/): `make readme`.

## Releases

Before merging a release to `main`, update the version in
`pyproject.toml` and `src/globalplasma/__init__.py`, and add the release
notes to `CHANGELOG.md`. The push to `main` creates a GitHub release
with a `vX.Y.Z` tag and publishes the package to PyPI with trusted
publishing (OIDC); see the [publishing
tutorial](https://max-models.github.io/globalplasma/development/publishing/).
