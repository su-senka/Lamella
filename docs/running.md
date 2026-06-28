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

From the repository root, because paths like `./data` and `./cpp/Feret` are relative. `data/` has to exist:

```sh
mkdir -p data
```

```python
import logging
from core import rng, tools
from core.runner import deform_tessellation

logging.basicConfig(level=logging.INFO)
rng.init(42)
cells, segments = deform_tessellation(
    macroscopic_strain=0.05,
    orientation_sample_path="params/ori_kappa_0_u_[0.0_0.0_1.0]_v_[1.0_1.0_1.0]_001.ori",
    tessellation_path="params/tessellation",
    inner_cells_path="params/inner_cells",
    max_lamellae_per_cell=3,
    min_distance_from_endpoints=0.05,
    min_distance_among_lamellae=0.05,
    min_lamella_width=0.05,
    max_lamella_width=0.5,
    growth_rates=[1.0, 1.2, 1.2, 1.0, 1.0],
    strain="StrainSymGLTwin",
    use_simul_annealing=False,
    target_path=None, param_path=None, neighbor_matrix_path=None,
    kappa=None, us=None, vs=None, use_moving_average=None,
    logger=logging.getLogger("lamella"),
)
tools.save_simulation_results(cells, "data/results.json")
```

## Parameters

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

`strain` picks the strain tensor stored with each grain in `results.json`. It doesn't affect the placement. `logger` is required.

## Input files

`params/` has one tessellation with 807 grains, 423 of them inner, and orientation samples for it:

- `ori_kappa_<k>_..._<001-010>.ori`: ten samples for each texture strength k = 0, 10, 20, 30, made with `utils/osamp.py`. The one without a number is an extra sample.
- `*_movavg.ori`: averaged over neighbouring grains with the neighbour matrix `M`. All `kappa_0` ones are the same file, and so is `test.ori`.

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

- Neper errors are only logged, and a `2scale.tess` left in `data/` from an earlier run is copied to `result/` again. Empty `data/` before a run.
- The second Neper pass can crash if a grain has a very thin layer. Layers under 0.001 are left out of `lam_wid` but still get a line in `cell<i>`. The example above with seed 42 is such a case, `results.json` is still written.
- Neper runs with `-regularization 1`, which changes the layers a bit. Volumes in `2scale.tess` differ from the placed ones.
- Euler angles are written in radians but Neper reads degrees, so don't use the orientations in the `.tess` files.
- `Feret` writes 101 values per grain and the code reads the first 100, so the grain volume is taken just short of the last cut.
- `solver.grow` always uses 10000 attempts, whatever is passed in.
- `utils/osamp.py` calls `np.random.seed(42)` on import.
