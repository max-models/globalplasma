# Changelog

All notable changes to this project are documented in this file and maintained manually. The
format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed

- CI: a pull request into `devel` runs the tests not marked `slow` on Python 3.13, and only the notebooks it changes. All of
  them run every night on `devel` and on pull requests into `main`. A failure of the nightly run opens an issue.
- The figures of the examples and tutorials stack their panels in one column, so they read on a
  phone.
- The units helpers now come from the plasma-params package (`plasma_params.units`).
- `GlobalModel` refuses a reaction that does not conserve charge, which gave a wrong electron
  density without a word.

### Fixed

- `GlobalModel.steady_state` no longer calls a state unconverged when round-off stops the root
  finder at the root: the residual decides, and the better of the two end points is returned.

### Added

- A live demo in the docs: the 0D magnetron in the browser, with sliders for the current and the
  pressure, and a CI check that the package runs in Pyodide.
- First version: the grid-free models of the former carafe package (reactions, species,
  `GlobalModel`, `RFDriver`, `Magnetron`, `IonizationRegion`, the neutralizer and the OpenCR
  reaction sets), with their tests, examples and docs.
