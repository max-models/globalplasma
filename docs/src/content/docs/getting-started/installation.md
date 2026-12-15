---
title: Installation
description: Create a Python environment and install globalplasma.
---

Install the package and its requirements with uv:

```bash
uv sync
```

In another project, add it with `uv add globalplasma`.

## Optional extras

| Extra  | Installs                                                  |
| ------ | --------------------------------------------------------- |
| `cr`   | OpenCR, for the collisional-radiative reaction sets       |
| `test` | `pytest`, `coverage` and what the tests need              |
| `docs` | the notebook runner and griffe for the API reference      |
| `dev`  | formatters and linters, plus the `test` and `docs` extras |

```bash
uv sync --extra dev
```
