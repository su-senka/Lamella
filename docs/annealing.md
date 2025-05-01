# Annealing runner

`annealing/` is the first version of the simulation. `runner.py` has the same pipeline as the later `core/runner.py`, but lamellae are always placed by simulated annealing (`sa.py`).

It doesn't run from here. `runner.py` and `sa.py` import `classes`, `solver`, `tools` and `const` from their own package, and only these two files are left. `core/const_ini.py` looks like its old `const.py`, it has the input paths `runner.py` asks for. To use annealing, set `use_simul_annealing` in `core/`.

Differences from `core/`:

- `inner_cells` stays 1-based, `core/runner.py` makes it 0-based. Both read the same file.
- The input paths are constants, not arguments.

## How a grain gets its lamellae

A grain twins if it's an inner grain and its Schmid factor is above the threshold for its size (0.4 for the smallest grain, 0.2 for the largest).

1. Start with evenly spaced lamellae, all at the minimum width.
2. Move every centre by up to ±D and every width by up to ±L. Retry up to 100 times until the result is allowed: far enough from the grain ends and from each other, widths within bounds.
3. The energy is the difference between the lamella volume and the target volume. Accept a worse state with probability `exp(-dE / T)`, where `T = T0 * alpha^k`.
4. Stop when the volume is within `tol` of the target, or after N temperatures with M trials each.

The settings are hard-coded in `perform_twinning`: `tol=0.01, N=1000, M=100, D=0.001, L=0.0005, T0=0.01, alpha=0.99`.

Each lamella has its own width here, `growth_rates` and `max_lamellae_per_cell` don't do anything.
