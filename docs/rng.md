# Random numbers

`core/rng.py` is xoshiro256** seeded through splitmix64, the same generator as `Tessa.Solver.Xoshiro256StarStar` in [Tessa](https://github.com/su-senka/Tessa). With the same seed both solvers draw the same numbers.

```python
from core import rng
rng.init(42)
```

Call `rng.init` once before `deform_tessellation`. Nothing in `core/` does it for you, and without it the first draw raises `RuntimeError`.

| Function | Draws |
|---|---|
| `next_double()` | float in [0, 1) |
| `uniform(lo, hi)` | float in [lo, hi) |
| `next_int(lo, hi)` | integer in [lo, hi], both ends included |

## Where it's used

- `solver.truncated_poisson`: one draw, inverse CDF
- `solver.place_lamellar_centers`: one draw per try
- `sa.py`: number of lamellae, moves and acceptance

`annealing/` and `utils/osamp.py` still use `random` and `np.random`.

Results can't be compared draw by draw with runs from before this version, those weren't seeded.
