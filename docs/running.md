# Running Lamella

## Setup

Python 3.10 or newer with `numpy scipy pandas matplotlib crystals`, [Neper](https://neper.info) on the PATH, and a C++ compiler with the [voro++](https://math.lbl.gov/voro++/) sources.

The first line of `cpp/Feret.cpp` and `cpp/Feret_tiny.cpp` includes voro++ by an absolute path. Change it to yours, then:

```sh
g++ -O3 -ffp-contract=off -o cpp/Feret cpp/Feret.cpp
g++ -O3 -ffp-contract=off -o cpp/Feret_tiny cpp/Feret_tiny.cpp
```

Keep `-ffp-contract=off`. With fused multiply-adds (the default of Clang on ARM) voro++ 0.4.6 gets the Feret interval of some grains wrong.

## Run

From the repository root:

```sh
python main.py --config model/config.json
```

`--assess` also compares the lamella volumes with the ones Neper made and saves a histogram to `data/dev.png`. Without `--config` it uses `model/config.json`.

`main.py` logs errors only, to the console and `simulation.log`.

`params/ori` is the orientation sample of the default config (no texture, moving average over neighbours).

## Config

| Field | Meaning |
|---|---|
| `macroscopic_strain` | applied strain along z |
| `tessellation_path` | one grain per line: `id x y z radius` |
| `inner_cells_path` | 1-based ids of the grains that may twin |
| `orientation_sample_path` | Bunge Euler angles in radians, one grain per line |
| `max_lamellae_per_cell` | most lamellae in a grain |
| `min_distance_from_endpoints` | gap to the grain ends |
| `min_distance_among_lamellae` | gap between lamellae |
| `min_lamella_width`, `max_lamella_width` | bounds on the half-width |
| `growth_rates` | relative width of the 1st, 2nd, ... lamella |
| `use_simul_annealing` | place lamellae by annealing |

`target_path`, `param_path`, `neighbor_matrix_path`, `kappa`, `us`, `vs` and `use_moving_average` are required but not used. They describe how the orientation file was made.

## Output

Everything goes to `data/`, and `small.tess` and `2scale.tess` are copied to `result/`. An old `result/` is deleted first.

| File | Contents |
|---|---|
| `normals`, `propensities`, `volume_fractions` | twin plane normal, Schmid factor and twin fraction per grain |
| `feret`, `volume_function` | Feret interval and volume function per grain |
| `feret_small` | Feret intervals inside the unit cube, `0 0` for grains outside |
| `results.json` | the grains in the unit cube with their lamellae |
| `seed`, `weight`, `ori`, `ori2`, `small_normals`, `lam_pos`, `lam_wid`, `cell<i>` | Neper input |
| `small.tess`, `2scale.tess` | tessellation without and with lamellae |

## Known problems

- Neper errors are only logged, and `main.py` hides them. The repository has a `data/2scale.tess` from an earlier run, and if the second Neper pass fails that old file is copied to `result/` and used by `--assess`. Delete it before a run.
- The second Neper pass can crash if a grain has a very thin layer. Layers under 0.001 are left out of `lam_wid` but still get a line in `cell<i>`.
- Neper runs with `-regularization 1`, which changes the layers a bit. Volumes in `2scale.tess` differ from the placed ones.
- Euler angles are written in radians but Neper reads degrees, so don't use the orientations in the `.tess` files.
- `Feret` writes 101 values per grain and the code reads the first 100, so the grain volume is taken just short of the last cut.
