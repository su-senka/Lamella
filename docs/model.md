# Model

Input is a Laguerre tessellation with one crystal orientation per grain. Output is the same tessellation with twin lamellae cut into some of the grains. The material is NiTi, B2 austenite twinning into B19' martensite.

`core/runner.py: deform_tessellation()` runs these steps:

| Step | Code |
|---|---|
| 1. Read tessellation, inner grains, orientations | `runner.import_*` |
| 2. Twinning system, Schmid factor and twin fraction per grain | `tools.generate_twin_parameters`, `crystal.py` |
| 3. Feret interval and volume function per grain | `cpp/Feret.cpp` |
| 4. Which grains twin | `runner.twinning_threshold` |
| 5. Place lamellae | `solver.grow` or `sa.simulated_annealing` |
| 6. Export through Neper | `tools.prepare_for_neper`, `cpp/Feret_tiny.cpp` |

## Twinning per grain

Only the '114' twinning system is used, with loading along z. For each grain the code picks the variant with the largest Schmid factor and gets the plane normal, the Schmid factor (called propensity in the code) and the strain along z that full twinning would give. The twin volume fraction is `macroscopic_strain` divided by that strain, clipped to [0, 1].

The lattice parameters are in `tools.initialize_lattice_parameters`, not taken from the CIF files.

## Feret interval and volume function

Lamellae are layers perpendicular to the twin plane normal, so placing them is a 1D problem. `Feret` projects each grain on its normal, relative to the generator, which gives an interval [a, b]. The volume function is the grain volume below 101 evenly spaced cuts along it, from a to b. The volume of a lamella is then a difference of two interpolated values.

All distances and widths in the config are fractions of b - a.

## Which grains twin

A grain twins if it's listed in `inner_cells` and its Schmid factor is above a threshold that depends on its volume V. The threshold goes from 0.4 for the smallest inner grain to 0.2 for the largest inner grain, interpolated with the Hall-Petch function `(6V/pi)^(-1/6)`. Boundary grains outside that volume range get 0.4 or 0.2.

## Placing lamellae

`solver.grow`, for each grain that twins:

1. The number of lamellae is 1 plus a Poisson draw truncated at `max_lamellae_per_cell - 1`. The Poisson mean is `max_lamellae_per_cell * rate`, where the rate is the twin fraction over the largest twin fraction of all grains, or `2 * (1 - fraction)` if the fraction is above 0.5. It's drawn once per grain (`FIXED_LAMELLAR_NUMBER`).
2. Centres are drawn one by one, uniformly, and rejected if too close to an earlier one (Matérn hard-core). If that keeps failing they're spaced evenly.
3. All lamellae share one width w, and lamella j has half-width `growth_rates[j] * w`. w is picked from 100 values between the allowed minimum and maximum so that the total volume is closest to the target.
4. Done if the volume is within 5% of the target. Otherwise start over from the centres, up to 10000 times.
5. After that the best attempt is used. If there wasn't any, the same is tried with one lamella, and if that fails too the grain gets none.

The bound at the grain ends and the check that the target volume is reachable both use the growth rates, so the outer lamellae stay `min_distance_from_endpoints` from the ends for any rates.

With `use_simul_annealing` the grain is handled by `core/sa.py` instead. It starts from 1 to 3 evenly spaced lamellae (always 3 at most, whatever the config says) and moves centres and widths at random until the volume is within 1% of the target. Each lamella has its own width there.

All draws come from `core/rng.py`, see [rng.md](rng.md).

## Neper export

Only the unit cube is exported. `Feret_tiny` computes the Feret intervals again with the grains cut by the cube, and the lamellae are clipped to them. The first Neper pass builds the grains (`small.tess`), the second splits them into layers (`2scale.tess`).
