# Lamella

Simulates deformation twinning in polycrystalline NiTi. Takes a Laguerre tessellation with a crystal orientation per grain, decides which grains twin under a given strain, fills them with twin lamellae and exports the result as a [Neper](https://neper.info) tessellation.

It was written for the master's thesis *Stochastic modeling of phenomena in polycrystalline materials* (2025) and the paper

> O. Kornijčuk, L. Heller, Z. Pawlas, V. Beneš, *Random marked nested tessellations applied to the modelling of deformation twinning in polycrystalline materials*, [arXiv:2507.14405](https://arxiv.org/abs/2507.14405)

It's kept as a reference and not developed further. The C# rewrite is [Tessa](https://github.com/su-senka/Tessa).

## Docs

- [docs/running.md](docs/running.md): setup, example, parameters, output
- [docs/model.md](docs/model.md): what the code computes
- [docs/rng.md](docs/rng.md): seeding
- [docs/annealing.md](docs/annealing.md): the old runner in `annealing/`
- [docs/chrono.md](docs/chrono.md): versions

## Layout

| Path | Contents |
|---|---|
| `core/` | the simulation, starts at `runner.deform_tessellation()` |
| `cpp/` | Feret intervals and volume functions, with voro++ |
| `annealing/` | the first runner, not used by `core/` |
| `utils/` | orientation sampling, crystallography, `.tess` reader, MSC Marc helpers |
| `model/` | NiTi crystal structures |
| `params/` | tessellation and orientation samples |

`core/crystal.py` and `orilib.py`, `projlib.py` and `crystallography_functions.py` in `utils/` are by L. Heller.
